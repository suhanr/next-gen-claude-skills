#!/usr/bin/env python3
"""SaaS / subscription unit economics and runway calculator. Transparent formulas, no magic.

    unit_economics.py --arpa 50 --gross-margin 0.8 --monthly-churn 0.03 \
        --cac 400 --cash 500000 --monthly-burn 40000 [--net-new-arr 300000] [--json]

Definitions (all monthly unless noted):
  customer lifetime (months) = 1 / monthly_churn
  LTV       = ARPA x gross_margin x lifetime
  LTV:CAC   = LTV / CAC                       (>= 3 is a common healthy benchmark)
  payback   = CAC / (ARPA x gross_margin)     (months; < 12 is a common target for SMB SaaS)
  runway    = cash / monthly_burn             (months)
  burn multiple = monthly_burn x 12 / net_new_ARR   (lower is better; < 1.5 is strong)
Benchmarks are rules of thumb, not laws: always compare against your segment and stage.
"""
import argparse
import json
import sys


def compute(arpa, gm, churn, cac=None, cash=None, burn=None, nnarr=None):
    r = {}
    if churn <= 0:
        raise SystemExit("monthly churn must be > 0")
    life = 1 / churn
    margin_per_month = arpa * gm
    ltv = margin_per_month * life
    r.update(customer_lifetime_months=round(life, 1), gross_profit_per_customer_month=round(margin_per_month, 2), ltv=round(ltv, 2))
    if cac:
        r["ltv_to_cac"] = round(ltv / cac, 2)
        r["cac_payback_months"] = round(cac / margin_per_month, 1) if margin_per_month > 0 else None
    if cash is not None and burn:
        r["runway_months"] = round(cash / burn, 1)
    if burn and nnarr:
        r["burn_multiple"] = round(burn * 12 / nnarr, 2)
    return r


def verdict(r):
    notes = []
    if "ltv_to_cac" in r:
        v = r["ltv_to_cac"]
        notes.append("LTV:CAC " + ("healthy (>=3)" if v >= 3 else "thin (1-3): improve retention, pricing or CAC" if v >= 1 else "losing money per customer (<1)"))
    if r.get("cac_payback_months") is not None:
        p = r["cac_payback_months"]
        notes.append("payback " + ("good (<12 mo)" if p < 12 else "slow (12-18 mo)" if p <= 18 else "long (>18 mo): cash-hungry"))
    if "runway_months" in r:
        w = r["runway_months"]
        notes.append("runway " + ("comfortable (>18 mo)" if w > 18 else "okay (12-18 mo)" if w >= 12 else "short (<12 mo): start raising or cut burn now"))
    return notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--arpa", type=float, required=True, help="avg revenue per account per month")
    ap.add_argument("--gross-margin", type=float, required=True, help="0-1")
    ap.add_argument("--monthly-churn", type=float, required=True, help="0-1, e.g. 0.03")
    ap.add_argument("--cac", type=float)
    ap.add_argument("--cash", type=float)
    ap.add_argument("--monthly-burn", type=float)
    ap.add_argument("--net-new-arr", type=float)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = compute(a.arpa, a.gross_margin, a.monthly_churn, a.cac, a.cash, a.monthly_burn, a.net_new_arr)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        for k, v in r.items():
            print(f"{k.replace('_', ' '):<34} {v}")
        print()
        for n in verdict(r):
            print("-", n)


if __name__ == "__main__":
    import signal
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)  # behave when piped to head
    sys.exit(main())
