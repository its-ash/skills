#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

WCAG_TEXT, WCAG_LARGE, WCAG_UI = 4.5, 3.0, 3.0

ROLES: dict[str, tuple[str | None, float]] = {
    "fine": ("text", 90.0),
    "body": ("text", 75.0),
    "label": ("text", 60.0),
    "placeholder": ("text", 60.0),
    "heading": ("text", 45.0),
    "cta": ("text", 45.0),
    "ui": ("ui", 30.0),
    "icon": ("ui", 30.0),
    "border": ("ui", 30.0),
    "focus": ("ui", 30.0),
    "divider": (None, 30.0),
    "disabled": (None, 30.0),
}

HEX_RE = re.compile(r"^#([0-9a-f]{3,4}|[0-9a-f]{6}|[0-9a-f]{8})$", re.I)
FN_RE = re.compile(r"^(rgba?|oklch|oklab)\(\s*(.+?)\s*\)$", re.I)


class InputError(ValueError):
    pass


@dataclass(frozen=True)
class RGBA:
    r: float
    g: float
    b: float
    a: float = 1.0


def _clamp(v: float) -> float:
    return min(1.0, max(0.0, v))


def _encode(c: float) -> float:
    c = _clamp(c)
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def _oklab_to_srgb(l: float, a: float, b: float, alpha: float) -> RGBA:
    l_ = (l + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (l - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (l - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_
    g = -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_
    bl = -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_
    return RGBA(_encode(r), _encode(g), _encode(bl), _clamp(alpha))


def _oklch_to_srgb(l: float, c: float, h: float, alpha: float) -> RGBA:
    rad = math.radians(h)
    return _oklab_to_srgb(l, c * math.cos(rad), c * math.sin(rad), alpha)


def _num(tok: str, pct_scale: float = 1.0) -> float:
    tok = tok.strip().lower()
    if tok == "none":
        return 0.0
    try:
        if tok.endswith("%"):
            return float(tok[:-1]) / 100 * pct_scale
        return float(tok.removesuffix("deg"))
    except ValueError as e:
        raise InputError(f"bad number '{tok}'") from e


def _split_args(body: str) -> tuple[list[str], str | None]:
    body, _, alpha = body.partition("/")
    parts = [p for p in re.split(r"[\s,]+", body.strip()) if p]
    alpha = alpha.strip() or None
    if alpha is None and len(parts) == 4:
        alpha = parts.pop()
    if len(parts) != 3:
        raise InputError(f"expected 3 channels in '{body}'")
    return parts, alpha


def parse_color(value: Any) -> RGBA:
    if isinstance(value, dict):
        return _parse_dtcg_color(value)
    if not isinstance(value, str):
        raise InputError(f"unsupported color value {value!r}")
    s = value.strip()
    if HEX_RE.match(s):
        h = s[1:]
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h)
        ch = [int(h[i : i + 2], 16) / 255 for i in range(0, len(h), 2)]
        return RGBA(*ch[:3], ch[3] if len(ch) == 4 else 1.0)
    m = FN_RE.match(s)
    if not m:
        raise InputError(f"unsupported color '{s}'")
    fn, (parts, alpha_tok) = m.group(1).lower(), _split_args(m.group(2))
    alpha = _clamp(_num(alpha_tok)) if alpha_tok else 1.0
    if fn.startswith("rgb"):
        r, g, b = (_clamp(_num(p, 255) / 255) for p in parts)
        return RGBA(r, g, b, alpha)
    if fn == "oklch":
        return _oklch_to_srgb(_num(parts[0]), _num(parts[1], 0.4), _num(parts[2]), alpha)
    return _oklab_to_srgb(_num(parts[0]), _num(parts[1], 0.4), _num(parts[2], 0.4), alpha)


def _parse_dtcg_color(v: dict[str, Any]) -> RGBA:
    space = str(v.get("colorSpace", "")).lower()
    comps = v.get("components")
    alpha = float(v.get("alpha", 1.0))
    if isinstance(comps, list) and len(comps) == 3 and all(isinstance(c, (int, float)) or c == "none" for c in comps):
        c = [0.0 if x == "none" else float(x) for x in comps]
        if space == "srgb":
            return RGBA(*(_clamp(x) for x in c), _clamp(alpha))
        if space == "srgb-linear":
            return RGBA(*(_encode(x) for x in c), _clamp(alpha))
        if space == "oklch":
            return _oklch_to_srgb(*c, alpha)
        if space == "oklab":
            return _oklab_to_srgb(*c, alpha)
    if isinstance(v.get("hex"), str):
        base = parse_color(v["hex"])
        return RGBA(base.r, base.g, base.b, _clamp(alpha))
    raise InputError(f"unsupported DTCG color (colorSpace={space or '?'}) without hex fallback")


def composite(fg: RGBA, bg: RGBA) -> RGBA:
    a = fg.a
    return RGBA(fg.r * a + bg.r * (1 - a), fg.g * a + bg.g * (1 - a), fg.b * a + bg.b * (1 - a), 1.0)


def wcag_luminance(c: RGBA) -> float:
    lin = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in (c.r, c.g, c.b)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def wcag_ratio(fg: RGBA, bg: RGBA) -> float:
    l1, l2 = sorted((wcag_luminance(fg), wcag_luminance(bg)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def _apca_y(c: RGBA) -> float:
    y = 0.2126729 * c.r**2.4 + 0.7151522 * c.g**2.4 + 0.0721750 * c.b**2.4
    return y if y > 0.022 else y + (0.022 - y) ** 1.414


def apca_lc(txt: RGBA, bg: RGBA) -> float:
    yt, yb = _apca_y(txt), _apca_y(bg)
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        sapc = (yb**0.56 - yt**0.57) * 1.14
        return 0.0 if sapc < 0.1 else (sapc - 0.027) * 100
    sapc = (yb**0.65 - yt**0.62) * 1.14
    return 0.0 if sapc > -0.1 else (sapc + 0.027) * 100


class TokenResolver:
    ALIAS = re.compile(r"^\{([^{}]+)\}$")

    def __init__(self, tree: dict[str, Any]):
        self.tree = tree

    def _node(self, path: list[str], ref: str) -> Any:
        node: Any = self.tree
        for key in path:
            if not isinstance(node, dict) or key not in node:
                raise InputError(f"unresolved token reference '{ref}'")
            node = node[key]
        return node

    def resolve(self, value: Any, seen: frozenset[str] = frozenset()) -> Any:
        ref, path = None, None
        if isinstance(value, str) and (m := self.ALIAS.match(value.strip())):
            ref = m.group(1)
            path = ref.split(".")
        elif isinstance(value, dict) and isinstance(value.get("$ref"), str):
            ref = value["$ref"]
            if not ref.startswith("#/"):
                raise InputError(f"only local $ref supported: '{ref}'")
            path = [p.replace("~1", "/").replace("~0", "~") for p in ref[2:].split("/")]
        if ref is None or path is None:
            return value
        if ref in seen:
            raise InputError(f"circular token reference '{ref}'")
        node = self._node(path, ref)
        if isinstance(node, dict) and "$value" in node:
            node = node["$value"]
        return self.resolve(node, seen | {ref})


@dataclass
class Check:
    fg_src: str
    bg_src: str
    role: str
    px: float
    weight: int
    ratio: float
    lc: float
    wcag_min: float | None
    apca_min: float

    @property
    def wcag_ok(self) -> bool:
        return self.wcag_min is None or self.ratio >= self.wcag_min

    @property
    def apca_ok(self) -> bool:
        return abs(self.lc) >= self.apca_min

    @property
    def ok(self) -> bool:
        return self.wcag_ok and self.apca_ok

    def as_dict(self) -> dict[str, Any]:
        return {
            "fg": self.fg_src,
            "bg": self.bg_src,
            "role": self.role,
            "px": self.px,
            "weight": self.weight,
            "wcag_ratio": round(self.ratio, 3),
            "wcag_min": self.wcag_min,
            "wcag_pass": self.wcag_ok,
            "apca_lc": round(self.lc, 1),
            "apca_min": self.apca_min,
            "apca_pass": self.apca_ok,
            "pass": self.ok,
        }


def evaluate(spec: dict[str, Any], resolver: TokenResolver | None) -> Check:
    try:
        fg_src, bg_src = spec["fg"], spec["bg"]
    except KeyError as e:
        raise InputError(f"pair missing {e.args[0]!r}: {spec}") from e
    role = str(spec.get("role", "body")).lower()
    if role not in ROLES:
        raise InputError(f"unknown role '{role}' (use {', '.join(ROLES)})")
    px = float(spec.get("px", 16))
    weight = int(spec.get("weight", 400))
    if px <= 0 or not 1 <= weight <= 1000:
        raise InputError(f"invalid px/weight in {spec}")
    res = (lambda v: resolver.resolve(v)) if resolver else (lambda v: v)
    bg = parse_color(res(bg_src))
    if bg.a < 1:
        if "backdrop" not in spec:
            raise InputError(f"bg '{bg_src}' is translucent; add 'backdrop'")
        bd = parse_color(res(spec["backdrop"]))
        if bd.a < 1:
            raise InputError("backdrop must be opaque")
        bg = composite(bg, bd)
    fg = composite(parse_color(res(fg_src)), bg)
    kind, apca_min = ROLES[role]
    if role == "body" and px < 14:
        apca_min = ROLES["fine"][1]
    large = px >= 24 or (px >= 18.66 and weight >= 700)
    wcag_min = {"text": WCAG_LARGE if large else WCAG_TEXT, "ui": WCAG_UI, None: None}[kind]
    return Check(str(fg_src), str(bg_src), role, px, weight, wcag_ratio(fg, bg), apca_lc(fg, bg), wcag_min, apca_min)


def _load_json(path: str) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except FileNotFoundError as e:
        raise InputError(f"file not found: {path}") from e
    except json.JSONDecodeError as e:
        raise InputError(f"invalid JSON in {path}: {e}") from e


def _report(checks: list[Check], as_json: bool) -> int:
    failed = [c for c in checks if not c.ok]
    if as_json:
        print(json.dumps({"total": len(checks), "passed": len(checks) - len(failed), "failed": len(failed),
                          "results": [c.as_dict() for c in checks]}, indent=2))
    else:
        for c in checks:
            wc = "n/a" if c.wcag_min is None else f"{c.ratio:.2f}:1>={c.wcag_min}"
            print(f"{'PASS' if c.ok else 'FAIL'}  {c.role:<11} WCAG {wc:<14} {'ok' if c.wcag_ok else 'X':<2} "
                  f"APCA Lc {c.lc:+6.1f}>={c.apca_min:<4} {'ok' if c.apca_ok else 'X':<2} {c.fg_src} on {c.bg_src}")
        print(f"\n{len(checks) - len(failed)}/{len(checks)} passed, {len(failed)} failed")
    return 1 if failed else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="WCAG 2.2 AA + APCA Lc contrast gate")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("pair", help="check one fg/bg pair")
    p.add_argument("fg")
    p.add_argument("bg")
    p.add_argument("--role", default="body", choices=list(ROLES))
    p.add_argument("--px", type=float, default=16)
    p.add_argument("--weight", type=int, default=400)
    p.add_argument("--backdrop")
    p.add_argument("--tokens")
    p.add_argument("--json", action="store_true")
    b = sub.add_parser("batch", help="check a JSON array of {fg,bg,role,px,weight,backdrop}")
    b.add_argument("pairs")
    b.add_argument("--tokens")
    b.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    try:
        tree = _load_json(args.tokens) if args.tokens else None
        if tree is not None and not isinstance(tree, dict):
            raise InputError("tokens file must be a JSON object")
        resolver = TokenResolver(tree) if tree is not None else None
        if args.cmd == "pair":
            spec = {"fg": args.fg, "bg": args.bg, "role": args.role, "px": args.px, "weight": args.weight}
            if args.backdrop:
                spec["backdrop"] = args.backdrop
            specs = [spec]
        else:
            specs = _load_json(args.pairs)
            if not isinstance(specs, list) or not specs or not all(isinstance(s, dict) for s in specs):
                raise InputError("pairs file must be a non-empty JSON array of objects")
        return _report([evaluate(s, resolver) for s in specs], args.json)
    except InputError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
