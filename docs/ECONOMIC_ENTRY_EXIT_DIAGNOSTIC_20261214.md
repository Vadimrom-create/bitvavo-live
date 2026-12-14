# Solaire / HUMAN SWING — paired entry-to-exit diagnostic, 14 Dec 2026

Research only. Issue #134. **NO GO** for a new exit policy, entry policy, or investment claim.

## Sources and frozen universe

- 75 ex-ante `BUY_SENT` from 2026-10-08 19:17:40 UTC through 2026-10-10 19:07:40 UTC, 44 markets. Fixed observation cutoff 2026-10-11 19:17:40 UTC.
- Archival public machine+book join from artifact `11711966113` (ZIP SHA-256 `6d3c335a144b624166ab02533198331e84f2b3a98c2dcb77fabd264741e8f560`).
- Public Bitvavo 5min traded candle bundle from artifact `11712443325` (ZIP SHA-256 `605c5e0c42521700dcd97c933aaa1e1d8988746f9e3e516a446fd3898795fdcf`). Bundle's **source candle hash** `6df783e699ae28ae63d791223000c4c5f11e1a660025521093154fba98b557d6` is checked in code. All three archived ZIPs were preserved in private Library `/Bitvavo-Audit/Checkpoints` on 12 October, even after GitHub Actions' retention period.
- Independently screened, *before outcomes*, 49 non-overlapping-in-24h market events out of 75; **this is only a proxy** for independent economic episodes. Market-wide correlated crypto risk is not controlled.
- Frozen research baseline: [PR #163](https://github.com/Vadimrom-create/bitvavo-live/pull/163) and [Oct 11 frozen MTM/exit audit](https://github.com/Vadimrom-create/bitvavo-live/blob/research/economic-signal-ledger-20261011/docs/ECONOMIC_FROZEN_EXIT_MTM_20261011.md).

## Counterfactual setup (NOT actual fills)

- Hypothetical 100 EUR passive-limit entry after an observed book, valid only in the first eligible 5min candle. No inferred fill in no-trade/missing entry bars; censor ambiguous entry-bar stop/target ordering.
- Same structural machine stop for all variants; compare machine `TP1` against `+5%`, `+10%` and `+20%` gross target from entry limit. If same post-entry candle touches both stop and target, stop wins. Adverse stop-open gap modeled.
- Model cost: fee 0.25% each way plus slip 0.10% each way. `STOP`/`TARGET` prints and first subsequent real `HORIZON` print **are not executable book quotes**. Unknown actual fills, actual realized PnL and liquidatable drawdown stay **NULL**.
- `STRICT` requires each 5min traded candle up to a decisive exit. An interval missing from the API censors a path if a decision still depends on that interval. `NO_TRADE_FLAT_PROXY` assumes absent candles indicate no transactions with unchanged last-trade price; it is a separate, labeled sensitivity scenario and never grants an entry on a missing bar. It cannot prove exit liquidity. Gap staleness beyond 12 hours is censored.
- Reports paired differences only on the intersection with complete conditional trajectories for all four targets, never reweights winner/loser membership. Those differences are diagnostic and must NOT be promoted as an entire-portfolio PnL: censoring depends on outcome and capital is not allocated across concurrent signals.

## Computed results from the unchanged archive

| Horizon and source method | TP1 trajectories closed / 75 | All four policies pairable | +10% vs TP1 paired conditional delta | Valid whole 75-episode portfolio? |
|---|---:|---:|---:|---|
| 4h STRICT | 11 | 11 | −15.70 EUR | **NO** |
| 4h flat-price proxy | 53 | 53 | +32.01 EUR | **NO** |
| 24h STRICT | 6 | 5 | −14.81 EUR | **NO** |
| 24h flat-price proxy | 53 | 53 | +62.63 EUR | **NO** |
| 48h STRICT | 1 | 1 | 0 EUR | **NO**, 49 alerts not mature |
| 48h flat-price proxy | 19 | 19 | +9.80 EUR | **NO**, 49 alerts not mature |
| 72h / 7d | 0 | 0 | NULL | **NO**, horizon not mature |

At **24h STRICT**, TP1 paths: 6 completed; 47 censored due to missing intervals; 21 first-candle passive limits not touched; 1 missing entry candle. Even the independent 49-event proxy has only **5** completed TP1 paths. Thus a legitimate net PnL for the complete fixed cohort is not identifiable.

At **24h flat-price proxy** all 53 hypothetically filled paths have a model outcome, but **21 alerts do not touch the entry limit and one has no entry trade candle**. These 53 paths produce conditional event PnL sums of TP1 **−39.65 EUR**, +5% **−38.30 EUR**, +10% **+22.99 EUR**, +20% **−68.63 EUR**. These sums are **not a capital-constrained portfolio** and are **not real profits**. The +10% vs TP1 paired +62.63 EUR has only **9 favorable differences, 11 unfavorable and 33 ties**. This thin, mixed and historical result must NOT cause a +10% rule change.

Baseline Oct 11 research with a different scenario (24h flat/no-trade proxy, original target, cash 2,300 EUR, 100 EUR stake, maximum ten concurrent positions) gave 29 modeled trades, **−7.49 EUR** net; first-real-print exit variant gave 28 trades, **−2.71 EUR**, but one losing RLC trade was removed through cash concurrency and the common 28 trades *worsened*. These portfolio diagnostics are not interchangeable with the 53-candidate sums above.

## Blocker beyond strategy: GitHub publication

Run [#47505465132](https://github.com/Vadimrom-create/bitvavo-live/actions/runs/47505465132), job `scan-heartbeat`, scanned **419 / 419** markets on 5 Dec 2026 at 09:51 UTC with 0 API errors declared; a subsequent `git push HEAD -> main` repeatedly failed: **`remote unpack failed: index-pack failed`**. Workflow status `failure` does NOT mean the public scan failed; it means **the result was not successfully published to the GitHub branch**. The job checked out a very large repository (log shows 694,833 files), but the exact server-side root cause of `index-pack` is **not proven**. No live collection after that run is certified.

Priorities: (1) restore reliable publication/cadence and verify GitHub artifact/commit for every scan, without changing signals; (2) freeze a new, truly prospective and independent 4h/24h/48h/72h/7d cohort with executable bid/ask snapshots at *entry and exit*; (3) compare the same 100 EUR entries, cash occupancy, baseline vs R2 vs exit targets using strict censoring and fee/slippage stress. Do not accumulate more overlapping shadows until accounting passes.

**Causal status:** no matching V4/R2 entry selection captured ex ante in this historical cohort; no private ChatGPT sessions/fills are used. `chatgpt_incremental_pnl_eur` = **NULL / NON MESURABLE**. God Layer in pause. No orders, stops, BUY thresholds, production workflow files or private data changed.

## Reproduction

Offline only, from archived public JSON inputs (do **not** substitute current retention-limited machine journal):

```bash
python research/frozen_entry_exit_audit.py \
  --books solaire-machine-book-join.json \
  --candles research-probe-closed-candles.json \
  --output frozen_entry_exit_audit.json
python -m unittest -v tests/test_frozen_entry_exit_audit.py
```

The produced JSON retains all censoring statuses and paired counts; no source private data or historical order fill is imported.