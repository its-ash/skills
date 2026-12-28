#!/usr/bin/env python3
"""
server-security-audit/scripts/compress_logs.py
Deterministic Drain3 semantic log compressor + Unicode sanitizer + Spotlighting wrapper.
Preserves top frequent templates AND rare anomalous templates for security triage.
"""
import argparse
import json
import re
import sys
from collections import Counter

# Strip zero-width spaces, BiDi overrides, C0/C1 controls (except \n, \t), and Unicode PUA (U+E000-F8FF)
INVISIBLE_RE = re.compile(
    r"[\x00-\x08\x0b-\x1f\x7f-\x9f\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff\ue000-\uf8ff]"
)

MASK_RULES = [
    (re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b"), "<IP>"),
    (re.compile(r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b"), "<UUID>"),
    (re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?\b"), "<TS>"),
    (re.compile(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2}\s+\d{2}:\d{2}:\d{2}\b"), "<TS>"),
    (re.compile(r"port\s+\d+", re.IGNORECASE), "port <PORT>"),
    (re.compile(r"\b0x[0-9a-fA-F]+\b"), "<HEX>"),
    (re.compile(r"\b\d{4,}\b"), "<NUM>"),
]


def sanitize(line: str) -> str:
    cleaned = INVISIBLE_RE.sub("", line).strip()
    return cleaned.replace("<<<UNTRUSTED_LOG_TELEMETRY", "[ESCAPED_DELIMITER]")


def fallback_mask(line: str) -> str:
    out = line
    for pattern, repl in MASK_RULES:
        out = pattern.sub(repl, out)
    return out


def compress_with_drain3(lines, max_clusters=500):
    from drain3 import TemplateMiner
    from drain3.template_miner_config import TemplateMinerConfig

    cfg = TemplateMinerConfig()
    cfg.drain_depth = 4
    cfg.drain_sim_th = 0.4
    cfg.drain_max_children = 100
    cfg.drain_max_clusters = max_clusters
    miner = TemplateMiner(config=cfg)

    samples = {}
    for raw in lines:
        clean = sanitize(raw)
        if not clean:
            continue
        masked = fallback_mask(clean)
        res = miner.add_log_message(masked)
        cid = res["cluster_id"]
        if cid not in samples:
            samples[cid] = clean[:220]

    clusters = [
        {
            "template": c.get_template(),
            "count": c.size,
            "sample": samples.get(c.cluster_id, ""),
        }
        for c in miner.drain.clusters
    ]
    return "drain3", clusters


def compress_with_fallback(lines):
    counts = Counter()
    samples = {}
    for raw in lines:
        clean = sanitize(raw)
        if not clean:
            continue
        tpl = fallback_mask(clean)
        counts[tpl] += 1
        if tpl not in samples:
            samples[tpl] = clean[:220]
    clusters = [
        {"template": tpl, "count": cnt, "sample": samples[tpl]}
        for tpl, cnt in counts.items()
    ]
    return "regex_fallback", clusters


def main():
    parser = argparse.ArgumentParser(description="Compress Linux logs for LLM security triage.")
    parser.add_argument("--input", "-i", help="Log file path (defaults to stdin)")
    parser.add_argument("--max-templates", type=int, default=40, help="Top frequent templates to output")
    parser.add_argument("--rare-threshold", type=int, default=3, help="Max count to qualify as a rare anomaly")
    parser.add_argument("--max-rare", type=int, default=25, help="Max rare templates to output")
    args = parser.parse_args()

    stream = open(args.input, "r", encoding="utf-8", errors="replace") if args.input else sys.stdin
    try:
        raw_lines = [line for line in stream]
    finally:
        if args.input:
            stream.close()

    total_lines = len(raw_lines)
    try:
        engine, clusters = compress_with_drain3(raw_lines)
    except ImportError:
        engine, clusters = compress_with_fallback(raw_lines)

    clusters.sort(key=lambda x: x["count"], reverse=True)
    top_clusters = clusters[: args.max_templates]
    rare_clusters = [c for c in clusters if c["count"] <= args.rare_threshold][: args.max_rare]

    reduction_pct = round((1.0 - (len(clusters) / max(total_lines, 1))) * 100.0, 2)
    payload = {
        "engine": engine,
        "input_lines": total_lines,
        "unique_templates": len(clusters),
        "line_reduction_pct": reduction_pct,
        "top_frequent_templates": top_clusters,
        "rare_anomalous_templates": rare_clusters,
    }

    print('<<<UNTRUSTED_LOG_TELEMETRY_BEGIN section="compressed_log_templates">>>')
    print(json.dumps(payload, indent=2))
    print('<<<UNTRUSTED_LOG_TELEMETRY_END section="compressed_log_templates">>>')


if __name__ == "__main__":
    main()
