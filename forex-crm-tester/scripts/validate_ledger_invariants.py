#!/usr/bin/env python3
"""Validate Forex CRM financial invariants on exported JSON fixtures.

Checks:
  1. Double-entry ledger balance: Sum(debits) == Sum(credits) per currency,
     minor-unit precision (JPY=0, USD/EUR/USC=2, KWD=3), non-negative cash
     balances, and unique (server_id, deal_ticket) keys.
  2. PAMM High-Water Mark (HWM) mid-period partial withdrawal scaling:
     crystallized performance fee on withdrawn net gain above post-fee HWM
     and proportional HWM reduction: new_hwm == old_hwm * (1 - withdraw_pct).
  3. Multi-tier IB/Sub-IB payout ceiling constraints:
     total chain payout <= chain_budget_cap and <= broker_net_revenue.
"""

from __future__ import annotations

import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_EVEN
import json
from pathlib import Path
import sys
from typing import Any

MINOR_UNITS: dict[str, int] = {"JPY": 0, "USD": 2, "EUR": 2, "GBP": 2, "USC": 2, "KWD": 3}
TOLERANCE = Decimal("0.0001")


def dec(val: Any, field: str) -> Decimal:
    try:
        return Decimal(str(val))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError(f"Invalid decimal for {field}: {val!r}") from exc


def quantize_currency(val: Decimal, currency: str) -> Decimal:
    places = MINOR_UNITS.get(currency.upper(), 2)
    step = Decimal("1") if places == 0 else Decimal("1").scaleb(-places)
    return val.quantize(step, rounding=ROUND_HALF_EVEN)


def check_ledger(entries: list[dict[str, Any]]) -> list[str]:
    errs: list[str] = []
    debits: dict[str, Decimal] = {}
    credits: dict[str, Decimal] = {}
    cash_balances: dict[tuple[str, str], Decimal] = {}
    seen_deals: set[tuple[str, str]] = set()

    for idx, row in enumerate(entries):
        ccy = str(row.get("currency", "USD")).upper()
        amt = dec(row.get("amount"), f"ledger[{idx}].amount")
        side = str(row.get("side", "")).lower()
        bucket = str(row.get("bucket", "cash")).lower()
        acct = str(row.get("account_key", ""))

        if amt < 0:
            errs.append(f"ledger[{idx}]: negative amount {amt} (use debit/credit side)")
        if amt != quantize_currency(amt, ccy):
            errs.append(f"ledger[{idx}]: precision mismatch {amt} for {ccy} (expected {MINOR_UNITS.get(ccy, 2)} dp)")

        if side == "debit":
            debits[ccy] = debits.get(ccy, Decimal("0")) + amt
            if bucket == "cash" and acct:
                cash_balances[(acct, ccy)] = cash_balances.get((acct, ccy), Decimal("0")) - amt
        elif side == "credit":
            credits[ccy] = credits.get(ccy, Decimal("0")) + amt
            if bucket == "cash" and acct:
                cash_balances[(acct, ccy)] = cash_balances.get((acct, ccy), Decimal("0")) + amt
        else:
            errs.append(f"ledger[{idx}]: invalid side {side!r} (expected 'debit' or 'credit')")

        server_id = row.get("server_id")
        deal_ticket = row.get("deal_ticket")
        if server_id is not None and deal_ticket is not None:
            key = (str(server_id), str(deal_ticket))
            if key in seen_deals and not row.get("allow_shared_ticket"):
                errs.append(f"ledger[{idx}]: duplicate (server_id, deal_ticket)={key}")
            seen_deals.add(key)

    for ccy in sorted(set(debits) | set(credits)):
        d_tot = debits.get(ccy, Decimal("0"))
        c_tot = credits.get(ccy, Decimal("0"))
        if d_tot != c_tot:
            errs.append(f"ledger[{ccy}]: unbalanced Debits({d_tot}) != Credits({c_tot})")

    for (acct, ccy), bal in sorted(cash_balances.items()):
        if bal < 0:
            errs.append(f"ledger[{acct},{ccy}]: negative cash balance {bal}")

    return errs


def check_pamm_hwm(cases: list[dict[str, Any]]) -> list[str]:
    errs: list[str] = []
    for idx, c in enumerate(cases):
        old_hwm = dec(c["old_hwm"], f"pamm[{idx}].old_hwm")
        equity_pre = dec(c["equity_before_withdrawal"], f"pamm[{idx}].equity_before_withdrawal")
        withdraw = dec(c["withdrawal_amount"], f"pamm[{idx}].withdrawal_amount")
        fee_rate = dec(c["perf_fee_rate"], f"pamm[{idx}].perf_fee_rate")
        reported_fee = dec(c["reported_crystallized_fee"], f"pamm[{idx}].reported_crystallized_fee")
        reported_new_hwm = dec(c["reported_new_hwm"], f"pamm[{idx}].reported_new_hwm")

        if equity_pre <= 0 or withdraw < 0 or withdraw > equity_pre:
            errs.append(f"pamm[{idx}]: invalid equity ({equity_pre}) or withdrawal ({withdraw})")
            continue

        withdraw_pct = withdraw / equity_pre
        net_gain = max(Decimal("0"), equity_pre - old_hwm)
        expected_fee = net_gain * withdraw_pct * fee_rate
        expected_new_hwm = old_hwm * (Decimal("1") - withdraw_pct)

        if abs(reported_fee - expected_fee) > TOLERANCE:
            errs.append(f"pamm[{idx}]: crystallized fee {reported_fee} != expected {expected_fee:.6f}")
        if abs(reported_new_hwm - expected_new_hwm) > TOLERANCE:
            errs.append(f"pamm[{idx}]: new HWM {reported_new_hwm} != expected {expected_new_hwm:.6f}")

    return errs


def check_ib_chains(chains: list[dict[str, Any]]) -> list[str]:
    errs: list[str] = []
    for idx, ch in enumerate(chains):
        cid = ch.get("chain_id", f"chain[{idx}]")
        cap = dec(ch["chain_budget_cap"], f"{cid}.chain_budget_cap")
        net_rev = dec(ch["broker_net_revenue"], f"{cid}.broker_net_revenue")
        lots = dec(ch.get("round_turn_lots", "1"), f"{cid}.round_turn_lots")
        payouts = [dec(t["payout"], f"{cid}.tiers[{i}].payout") for i, t in enumerate(ch.get("tiers", []))]
        total_payout = sum(payouts, Decimal("0"))
        max_cap = cap * lots
        max_rev = net_rev * lots

        if any(p < 0 for p in payouts):
            errs.append(f"ib[{cid}]: negative tier payout in {payouts}")
        if total_payout > max_cap + TOLERANCE:
            errs.append(f"ib[{cid}]: total payout {total_payout} exceeds chain cap {max_cap}")
        if total_payout > max_rev + TOLERANCE:
            errs.append(f"ib[{cid}]: margin leak — total payout {total_payout} exceeds broker net revenue {max_rev}")

    return errs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Forex CRM ledger, PAMM HWM, and IB cap invariants.")
    parser.add_argument("fixture", type=Path, help="Path to JSON fixture file")
    args = parser.parse_args(argv)

    if not args.fixture.is_file():
        print(f"ERROR: fixture not found: {args.fixture}", file=sys.stderr)
        return 2

    data = json.loads(args.fixture.read_text(encoding="utf-8"))
    errors: list[str] = []
    if "ledger" in data:
        errors.extend(check_ledger(data["ledger"]))
    if "pamm_hwm" in data:
        errors.extend(check_pamm_hwm(data["pamm_hwm"]))
    if "ib_chains" in data:
        errors.extend(check_ib_chains(data["ib_chains"]))

    if errors:
        print(f"FAILED ({len(errors)} invariant violation(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("OK: all Forex CRM ledger, PAMM HWM, and IB chain invariants passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
