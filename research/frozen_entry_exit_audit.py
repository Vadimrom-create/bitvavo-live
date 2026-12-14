#!/usr/bin/env python3
"""Research-only paired stop/target audit of the October frozen Solaire cohort.

Reads two already frozen PUBLIC artifacts, never fetches live prices, places
orders or accesses private exchange/ChatGPT data. A candle high reaching a
price DOES NOT prove a 100 EUR fill or a realizable gain.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

STEP = timedelta(minutes=5)
FEE = 0.0025
SLIP = 0.001
STUDY_HOURS = (4, 24, 48, 72, 168)
TARGETS = ("tp1", "plus5", "plus10", "plus20")


def utc(s):
    z = datetime.fromisoformat(s.replace("Z", "+00:00"))
    if z.utcoffset() != timedelta(0):
        raise ValueError("requires an explicit UTC timestamp")
    return z


def candle_hash(markets):
    return hashlib.sha256(json.dumps(markets, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()


def fixed_universe(book, bundle):
    if book.get("schema") != "solaire_economic_machine_book_join_v1":
        raise ValueError("unexpected machine ledger schema")
    if bundle.get("schema") != "solaire_closed_5m_candles_bundle_v1":
        raise ValueError("unexpected candle bundle schema")
    if bundle.get("source_sha256") != candle_hash(bundle["markets"]):
        raise ValueError("frozen candle hash mismatch")
    if bundle.get("source_sha256") != "6df783e699ae28ae63d791223000c4c5f11e1a660025521093154fba98b557d6":
        raise ValueError("different candle cohort; not the Oct 11 frozen source")
    asof = utc(bundle["asof_utc"])
    t0, t1 = asof - timedelta(hours=72), asof - timedelta(hours=24, minutes=10)
    records = sorted((r for r in book["records"]
        if r.get("decision_type") == "BUY_SENT" and t0 <= utc(r["observed_at_utc"]) <= t1),
        key=lambda r: (r["observed_at_utc"], r["decision_id"]))
    if len(records) != 75 or len({r["market"] for r in records}) != 44:
        raise ValueError("frozen ex-ante 75-signal / 44-market cohort changed")
    if len({r["decision_id"] for r in records}) != len(records):
        raise ValueError("duplicated machine decision IDs")
    for r in records:
        if r.get("historical_book_evidence", {}).get("book_observation_status") != "MATCHED_PUBLIC_BOOK_ESTIMATE":
            raise ValueError("missing frozen book observation")
    return asof, records


def index_bars(bundle, asof):
    indexed = {}
    for m, bars in bundle["markets"].items():
        out = {}
        for b in bars:
            t = utc(b["start_utc"])
            if t.minute % 5 or t.second or t.microsecond or t + STEP > asof or t in out:
                raise ValueError(f"bad/duplicate/future candle {m}")
            o, h, l, c = (float(b[k]) for k in ("open", "high", "low", "close"))
            if not (0 < l <= min(o, c) <= max(o, c) <= h):
                raise ValueError(f"OHLC inconsistent {m}")
            out[t] = (o, h, l, c)
        indexed[m] = out
    return indexed


def bar_boundary(dt):
    n = int(dt.timestamp())
    return datetime.fromtimestamp((n // 300 + 1) * 300, timezone.utc)


def outcome(r, bars, asof, hours, target_kind, proxy_no_trade):
    """Fixed one-candle limit entry; stop before target if same exit candle.

    Return UNKNOWN when outcome depends on missing intervals under strict mode.
    Flat/no-trade proxy marks gaps, but all exits are only PRICE PROXIES.
    """
    t_dec = utc(r["observed_at_utc"])
    book = r["historical_book_evidence"]
    t_book = utc(book["book_available_at_utc"])
    start = max(t_dec, t_book)
    limit = float(r["machine_plan"]["entry_limit_eur"])
    stop = float(r["machine_plan"]["stop_eur"])
    targets = {"tp1": float(r["machine_plan"]["tp1_eur"]),
               "plus5": limit * 1.05, "plus10": limit * 1.10,
               "plus20": limit * 1.20}
    target = targets[target_kind]
    if not (0 < stop < limit < target):
        raise ValueError("invalid entry/stop/target")
    if start + timedelta(hours=hours) > asof:
        return {"status":"NOT_MATURED", "net_eur":None}
    entry_t = bar_boundary(start)
    entrybar = bars.get(entry_t)
    if entrybar is None:
        # Never backfill an entry with an interpolated zero-trade bar.
        return {"status":"ENTRY_BAR_MISSING", "net_eur":None}
    o,h,l,c = entrybar
    if l > limit:
        return {"status":"LIMIT_NOT_TOUCHED", "net_eur":None}
    if o <= stop:
        return {"status":"INVALIDATED_AT_ENTRY_OPEN", "net_eur":None}
    if l <= stop or h >= target:
        return {"status":"ENTRY_ORDER_UNKNOWN", "net_eur":None}
    expiry = start + timedelta(hours=hours)
    horizon_end = datetime.fromtimestamp(int(expiry.timestamp())//300*300, timezone.utc)
    if entry_t + STEP > horizon_end:
        return {"status":"NO_EXIT_WINDOW", "net_eur":None}
    t=entry_t+STEP
    gap=0
    path_mfe=-float('inf');path_mae=float('inf')
    exit_reason=None
    exit_px=None
    exit_t=None
    while t < horizon_end:
        b=bars.get(t)
        if b is None:
            if not proxy_no_trade:
                return {"status":"CENSORED_GAP", "net_eur":None}
            # Unpublished 5-min intervals: flat-price hypothesis at last traded close.
            # Stop if >12h of absent prints: no basis for a price/exit assumption.
            next_found=t+STEP
            while next_found < horizon_end and bars.get(next_found) is None:
                next_found+=STEP
            if (next_found-t) > timedelta(hours=12):
                return {"status":"CENSORED_LONG_GAP", "net_eur":None}
            gap+=1; t+=STEP;continue
        o,h,l,c=b
        path_mfe=max(path_mfe, (h/limit-1)*100)
        path_mae=min(path_mae, (l/limit-1)*100)
        if l <= stop:
            exit_reason="STOP_FIRST";exit_px=min(stop,o);exit_t=t+STEP;break
        if h >= target:
            exit_reason="TARGET";exit_px=target;exit_t=t+STEP;break
        t+=STEP
    if exit_px is None:
        # Use the first real post-expiry trade, no 'stale last-price instant exit'.
        after=sorted(t for t in bars if t >= horizon_end)
        if not after:
            return {"status":"NO_REAL_POST_HORIZON_PRINT", "net_eur":None}
        t=after[0]
        if t - horizon_end > timedelta(hours=12):
            return {"status":"POST_HORIZON_PRINT_STALE", "net_eur":None}
        exit_reason="HORIZON_NEXT_PRINT";exit_px=bars[t][0];exit_t=t+STEP
    # Fee charged each way. 100 EUR stake includes entry fee.
    buy=limit*(1+SLIP)
    sell=exit_px*(1-SLIP)
    quantity=100/(buy*(1+FEE))
    proceeds=quantity*sell*(1-FEE)
    net=proceeds-100
    return {"status":"MODEL_CLOSED", "net_eur":round(net,6),
            "exit_reason":exit_reason,"exit_at_utc":exit_t.isoformat(),
            "entry_at_utc":(entry_t+STEP).isoformat(),
            "gap_count_proxy":gap,"path_mfe_pct_seen":None if path_mfe==-float('inf') else round(path_mfe,4),
            "path_mae_pct_seen":None if path_mae==float('inf') else round(path_mae,4)}


def analyze(book, bundle):
    asof,rs=fixed_universe(book,bundle)
    bars=index_bars(bundle,asof)
    selected=[];most_recent={}
    for r in rs:
        t=utc(r["observed_at_utc"])
        # Ex-ante independence proxy: no overlapping 24h windows for same market.
        if r["market"] not in most_recent or t - most_recent[r["market"]] >= timedelta(hours=24):
            selected.append(r["decision_id"]);most_recent[r["market"]]=t
    group=set(selected)
    cells={}
    for h in STUDY_HOURS:
        for mode in ("STRICT", "NO_TRADE_FLAT_PROXY"):
            by_target={}
            full=[]
            for k in TARGETS:
                per={r["decision_id"]:outcome(r,bars[r["market"]],asof,h,k,mode=="NO_TRADE_FLAT_PROXY") for r in rs}
                ct=Counter(x["status"] for x in per.values())
                closed={rid:x for rid,x in per.items() if x["status"]=="MODEL_CLOSED"}
                by_target[k]={"status_counts":dict(ct),"closed_count":len(closed),"net_sum_conditional_eur":round(sum(x["net_eur"] for x in closed.values()),5) if closed else None,
                              "target_first":sum(x.get("exit_reason")=="TARGET" for x in closed.values()),
                              "stop_first":sum(x.get("exit_reason")=="STOP_FIRST" for x in closed.values()),
                              "independent_closed_count":sum(rid in group for rid in closed),
                              "model_portfolio_pnl_eur":None,"real_pnl_eur":None}
                full.append(per)
            allids=set.intersection(*(set(rid for rid,x in p.items() if x["status"]=="MODEL_CLOSED") for p in full))
            paired={}
            for j in range(1,len(TARGETS)):
                diffs=[full[j][rid]["net_eur"]-full[0][rid]["net_eur"] for rid in allids]
                paired[TARGETS[j]+"_vs_tp1"]={"paired_closed_count":len(allids),"net_delta_conditional_eur":round(sum(diffs),5) if diffs else None,"wins":sum(d>0.000001 for d in diffs),"losses":sum(d< -0.000001 for d in diffs),"ties":sum(abs(d)<=0.000001 for d in diffs)}
            cells[f"{h}h_{mode}"]={"targets":by_target,"paired_complete_ids":len(allids),"paired":paired,
                                     "full_closed_75":len(allids)==75,
                                     "full_closed_independent":all(rid in allids for rid in group),
                                     "economic_verdict":"NON_MESURABLE_REAL_AND_FULL_COHORT"}
    return {"schema":"solaire_frozen_entry_exit_paired_audit_v1", "study":"Oct 8-10 2026 fixed 75 public signals",
            "asof_utc":asof.isoformat(),"frozen_candle_sha256":bundle["source_sha256"],
            "machine_book_sha256":book["source"]["sha256"],"n_signals":len(rs),"n_markets":44,
            "independent_market_24h_nonoverlap_count":len(group),"overlap_excluded_count":len(rs)-len(group),
            "costs":{"stake_eur":100,"fee_each_way":FEE,"adverse_slip_each_way":SLIP},
            "caveat":"All PnL fields refer to hypothetical printed-price fills; missing paths are censored. Full-portfolio and real PnL always NULL. Paired-only intersection is subject to missingness and outcome-dependent censoring, NOT a valid strategy comparison. 1.4/1.5/1.6R TP policies not explicitly tested here; TP1 is compared with +5/+10/+20 pct hypothetical targets. No 7-day horizon maturity.",
            "horizons":cells,"real_bitvavo_pnl_eur":None,"full_cohort_model_portfolio_pnl_eur":None,
            "go_live":False}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--books",required=True)
    p.add_argument("--candles",required=True)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    r=analyze(json.loads(Path(a.books).read_text()),json.loads(Path(a.candles).read_text()))
    Path(a.output).write_text(json.dumps(r,indent=2,ensure_ascii=False,sort_keys=True)+"\n")
    print("75 frozen; independent",r["independent_market_24h_nonoverlap_count"])
    for h in (4,24,48,72,168):
      for mode in ("STRICT","NO_TRADE_FLAT_PROXY"):
        z=r["horizons"][f"{h}h_{mode}"]
        print(h,mode,"paired",z["paired_complete_ids"],"tp1",z["targets"]["tp1"]["status_counts"],"delta+5",z["paired"]["plus5_vs_tp1"])
    print("REAL_PNL=NULL; not executable")

if __name__=="__main__":main()