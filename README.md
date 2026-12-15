# performance_tracker

Backtest-vs-live performance tracker for the co-shipped book on CME-Server2
(pyexec, environment prod_yingxi). Self-contained: reads cnexec DATA files
only, imports no cnexec code.

This local repo is the CANONICAL git repo (remote: cpeiren/performance_tracker,
private). CME-Server2 holds a plain-file deployment with NO git credentials --
github.com HTTPS is blocked from the box and we deliberately keep no key there.
Data flows box -> local -> GitHub via daily_publish.sh.

Daily flow (driven by the local daily Claude session, see
ensemble_analysis/STRATEGY_HEALTH_CHECK.md section M):
1. Local: ensemble_analysis/scripts/ship_backtest_pnl.py ships the 7
   backtest series (2026, full-size) to CME-Server2:performance_tracker/incoming/.
2. Box:   ssh CME-Server2 'cd performance_tracker && ./run_daily.sh'
   -- ingest (sha256-validated) -> recompute the full live-vs-backtest bridge
   (tracker/reconcile.py holds the exact accounting identity) -> write
   reports/daily/<D>.md + .png (and latest.md / latest.png). Idempotent.
3. Local: ./daily_publish.sh -- scp data/ + reports/ off the box into this
   repo, commit, push with local credentials.

Code changes: edit here, then ./deploy.sh to push code files to the box.

Inputs (on the box):
- Live: ~/cnexec/pnl/{daily_summary.csv,daily_pnl_<D>.csv,state_<D>.json},
  ~/cnexec/analysis/exec_summary.csv, ~/cnexec/pyexec_runs/detail/<D>.jsonl,
  ~/cnexec/inbox/{ks,fundamental,forward}/ (dated books, snap prices, ks
  backtest summary).
- Backtest: incoming/payload_* shipped by
  ensemble_analysis/scripts/ship_backtest_pnl (7 strategies, 2026, full-size,
  plus the forward merge weights and per-source component books).

Regimes (detected per day from the run records, never by date):
- LEGACY (live start 2026-08-18 .. 2026-08-28): the account traded the ks +
  fundamental per-source books unweighted; expected = bt_scale x (ks + fund).
- FORWARD (2026-08-31 on): the account trades ONE merged book of all
  signals, weighted upstream (Execution/weights_forward.json); expected =
  bt_scale x sum_i w_i x bt_i, the ideal book is the shipped forward book, and
  per-strategy live attribution is HOLDINGS: each strategy's previous-day
  weighted book x scale x the settlement move, with the remainder (fills vs
  settlement, lot rounding) in a `trading` bucket; every day foots to live
  gross (pro-rata by lots until 2026-11-03, see tracker/attribution.py).
  Weights and component books are pinned per day, first write wins.

The bridge (account-level, gross):
  live_gross = bt_scale x bt_gross - exec_cost + marking + bookdiff + intraday
               + residual
  bt_scale is the scale of the book that EARNED the row (the last scale
  before the day, reconcile.bt_scale_for), not the day's own: on a scale
  change the row still describes yesterday's book (2026-12-15, 1.0 -> 1.6).
  live_net   = live_gross - fees + broker_residual
Missing live days accrue into a sticky bucket and are excluded from cum sums.
As-shipped basis: each live day's backtest inputs are PINNED (data/state.json
bt_pinned) once the day matures; upstream history regenerations (model
updates) never rewrite already-reconciled days -- divergence is alerted once
and counted in Data health.
Alerts (top of every report): missing days, stale inbox, scale changes,
merge weight changes, missing forward/component books, backtest history
revisions, unbenchmarked slippage, broker diffs, residual blowouts, ship
staleness, ks cross-check.
- BACKTEST REVISED compares every mature row (date < series max) against the
  values stored at the previous run (state.json backtest_mature_rows), so it
  fires only when a value actually moved; dates carried by the pins are left
  to the BT REVISED vs PINS alert.  (Until 2026-09-02 it hashed the whole
  stable region, which grows daily, so it fired for all seven books every day.)
- Window alignment (2026-09-08): a backtest row D is 09:00(D)->09:00(D+1),
  a live day is settle(D-1)->settle(D).  The marking term benchmarks at each
  contract's FIRST decision price of the day, so live re-marked is
  09:00(D-1)->09:00(D), and live day D is bridged against backtest row D-1
  (config.BT_ROW_LAG; stat_arb's ledger already books on the realisation
  date, lag 0).  Before this the bench was the last decision (1330) and the
  row was D: every overnight leg sat in the residual with one sign on D and
  its mirror on D+1, and the 2026-09-04 weekend leg alone was -85.8k.
- RESIDUAL still excuses a break-out that a neighbouring day mirrors
  (contracts first decided after 09:00, or with no decision price, straddle
  their own leg); the latest day is judged once the next one reconciles.

Tests: `python -m pytest tests/` (pure functions only; nothing touches the
box).

Optional cron on the box (owner installs; report generation only -- publish
still happens from the local session):
  15 9 * * 1-5 cd $HOME/performance_tracker && ./run_daily.sh >> run.log 2>&1

Weekly summary (tracker/weekly.py, run_weekly.sh): a high-level read of the
week -- book vs backtest, strategies (best/worst, gap vs backtest), sectors
(config.SECTORS), sector x strategy, best/worst products with the strategy
that drove each -- next to the prior week, 4 weeks and live-to-date.  Built
only from the CSVs the daily run writes under data/; recomputes and writes
nothing there, so it never consumes the daily run's once-only alerts.  Output:
reports/weekly/<Friday>.md + reports/latest_weekly.md (published by
daily_publish.sh with the rest of reports/).  Saturday cron (box clock is
UTC; 01:00 UTC = 09:00 CST, after Friday's daily run):
  0 1 * * 6 cd $HOME/performance_tracker && ./run_weekly.sh >> weekly.log 2>&1
Backfill or rerun any week: ./run_weekly.sh --asof YYYY-MM-DD.
