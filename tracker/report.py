"""Daily report: one markdown, one png. Brief enough for one read. ASCII only."""

from __future__ import annotations

import shutil

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

import config as C
from . import attribution
from . import io_live
from . import stats as S


def _f(x, dp=0):
    if x is None or pd.isna(x):
        return "-"
    return f"{x:+,.{dp}f}"


def _stat_row(name: str, p: dict) -> str:
    tag = " (small sample)" if p.get("small_sample") else ""
    sh = f"{p['sharpe']:.2f}" if p.get("sharpe") is not None else "-"
    mdd = _f(p.get("mdd"))
    hit = f"{p['hit'] * 100:.0f}%" if p.get("hit") is not None else "-"
    return (f"| {name} | {p['n_days']} | {_f(p.get('total'))} | {sh} | "
            f"{mdd} | {hit} |{tag}")


def _bps(cny: float, notional: float) -> str:
    return f"{1e4 * cny / notional:+.2f}" if notional else "-"


def _vintage_section(a, vint: pd.DataFrame, restate: pd.Series | None) -> None:
    """Which series the numbers are built on: as-shipped pins (the bridge)
    vs the current series, and the vintage behind every restatement."""
    if not len(vint) and (restate is None or not len(restate)):
        return
    a("## Backtest vintages (full series kept on every restatement)")
    if restate is not None and len(restate):
        a("expected on the CURRENT series minus expected on the as-shipped pins, live window, "
          "weighted CNY (the bridge uses the pins):")
        a("| strategy | restated |")
        a("|---|---|")
        for k, v in restate.items():
            a(f"| {k} | {_f(v)} |")
        a(f"| all | {_f(restate.sum())} |")
    if len(vint):
        last = vint.groupby("strategy").tail(1)
        a("| strategy | vintages | latest | cause | commit | rows restated | net change (full size) |")
        a("|---|---|---|---|---|---|---|")
        for _, r in last.iterrows():
            n = int((vint["strategy"] == r["strategy"]).sum())
            commit = str(r["source_commit"])[:7] if isinstance(r["source_commit"], str) else "-"
            a(f"| {r['strategy']} | {n} | {r['vintage']} | {r['cause']} | {commit} | "
              f"{int(r['n_restated'])} | {_f(float(r['net_change']))} |")
        a("full series: data/backtest/vintages/<strategy>/; index: data/backtest/vintages/index.csv")
    a("")


def _paper_section(a, paper: dict[str, dict]) -> None:
    """Strategies paused by weight: tracked, not traded."""
    if not paper:
        return
    a("## Paper strategies (weight 0 in the forward book: tracked, not traded)")
    a("| strategy | weight 0 since | bt since (full) | bt last 20d | drawdown now | worst before pause "
      "| 60d Sharpe | paper-live since (full) | paper days | book coverage |")
    a("|---|---|---|---|---|---|---|---|---|---|")
    for k, p in paper.items():
        sh = "-" if pd.isna(p["sharpe_60d"]) else f"{p['sharpe_60d']:.2f}"
        cov = "-" if pd.isna(p["paper_coverage"]) else f"{100 * p['paper_coverage']:.0f}%"
        a(f"| {k} | {p['since']} | {_f(p['bt_since'])} | {_f(p['bt_20d'])} | {_f(p['dd_now'])} | "
          f"{_f(p['dd_worst_before'])} | {sh} | {_f(p['paper_since'])} | {p['paper_days']} | {cov} |")
    a("paper-live = the strategy's own pinned full-size book of D-1 x the settlement-to-settlement move "
      "of D, priced like the live attribution, on contracts the day's state capture marks (coverage). "
      "Re-entry: owner's call, at an attended "
      "morning merge; reweighting is Execution/weights_forward.json + weights_changelog.csv.")
    a("")


def _bt_scale(live: pd.DataFrame) -> pd.Series:
    """Per day, the scale the bridge priced the backtest row at (the book
    that earned it -- reconcile.bt_scale_for); older frames fall back to the
    day's own scale."""
    for col in ("bt_scale", "scale"):
        if col in live.columns:
            return live[col]
    return pd.Series(1.0, index=live.index)


def per_strategy_daily(live: pd.DataFrame, bt_bridge: pd.DataFrame | None,
                       attribution: pd.DataFrame) -> pd.DataFrame:
    """Per-day, per-strategy expected vs live-attributed pnl, long format.

    Columns: day, strategy, expected, attributed, gap (= attributed -
    expected). ``expected`` is the bridge's per-strategy weighted full-size
    row times the scale that earned it (bt_scale) -- the same numbers the "Per strategy" table
    sums over the whole live window, so the per-strategy gaps foot to
    ``expected - live_gross`` there. A strategy absent from either input on
    a day contributes 0 for that side, except a NaN bridge cell (its
    backtest row has not shipped): expected and gap stay blank, because
    ``attributed - 0`` would print the sleeve's whole P&L as a gap. Pure.
    """
    rows = []
    if not len(live):
        return pd.DataFrame(columns=["day", "strategy", "expected", "attributed", "gap"])
    scale = _bt_scale(live)
    for key in C.STRATEGIES:
        exp = pd.Series(0.0, index=live.index)
        if bt_bridge is not None and key in bt_bridge.columns:
            exp = bt_bridge[key].reindex(live.index)
            exp[~live.index.isin(bt_bridge.index)] = 0.0
            exp = exp * scale
        att = pd.Series(0.0, index=live.index)
        if len(attribution) and key in attribution.columns:
            att = attribution[key].reindex(live.index).fillna(0.0)
        for day in live.index:
            e, l = float(exp[day]), float(att[day])
            rows.append({"day": day, "strategy": key, "expected": e,
                         "attributed": l, "gap": l - e})
    return pd.DataFrame(rows, columns=["day", "strategy", "expected", "attributed", "gap"])


def _day_table(a, wide: pd.DataFrame, cols: list[str]) -> None:
    """Rows = days, columns = `cols`, plus a row total and a sum row."""
    a("| day | " + " | ".join(cols) + " | total |")
    a("|---|" + "---|" * (len(cols) + 1))
    for day, row in wide.iterrows():
        a(f"| {day} | " + " | ".join(_f(row[c]) for c in cols)
          + f" | {_f(row[cols].sum())} |")
    a("| sum | " + " | ".join(_f(wide[c].sum()) for c in cols)
      + f" | {_f(wide[cols].sum().sum())} |")


def _product_section(a, days: list[str], n_days: int = 10,
                     n_worst: int = 15, n_best: int = 10) -> None:
    """Live gross P&L by product root: the last `n_days` as columns, ranked
    by their sum (worst first), so a bleeding product is one read.  The full
    per-day series goes to data/product_daily.csv."""
    pp = io_live.product_daily_pnl(days)
    if not len(pp):
        return
    pp.to_csv(C.DATA / "product_daily.csv", index=False)
    wide = pp.pivot(index="product", columns="day", values="total_pnl").fillna(0.0)
    tail_days = sorted(wide.columns)[-n_days:]
    t = wide[tail_days].copy()
    t["sum"] = t.sum(axis=1)
    t["window"] = wide.sum(axis=1)
    t = t.sort_values("sum")
    show = pd.concat([t.head(n_worst), t.iloc[n_worst:].tail(n_best)])
    rest = t.drop(show.index)
    cols = tail_days + ["sum", "window"]

    a(f"## Live P&L by product, last {len(tail_days)} reconciled days "
      "(gross CNY, worst first)")
    a("| product | " + " | ".join(d[5:] for d in tail_days)
      + f" | {len(tail_days)}d sum | live window |")
    a("|---|" + "---|" * len(cols))

    def prow(label, r):
        a(f"| {label} | " + " | ".join(_f(r[c]) for c in cols) + " |")

    for prod, r in show.iloc[:n_worst].iterrows():
        prow(prod, r)
    if len(rest):
        prow(f"other ({len(rest)})", rest.sum())
    for prod, r in show.iloc[n_worst:].iterrows():
        prow(prod, r)
    prow("all products", t.sum())
    a("executor total_pnl (holding + trading, settlement-to-settlement once "
      "the next capture lands, before fees) summed by product root; 'all "
      "products' foots to live gross. "
      "Full series: data/product_daily.csv")
    a("")


def _strategy_product_section(a, days: list[str], forward_flags, weights_hist,
                              scales, n_days: int = 10, n_cells: int = 15) -> None:
    """Which product each strategy lost in -- the cross the two tables above
    cannot give on their own.

    ``Per strategy`` says a sleeve bled; ``by product`` says a product bled.
    Only the cross says whether one strategy owns a product's loss or several
    are in it together, which is the difference between a broken signal and a
    market move.  Same split as the bucket table, so the rows sum
    back to it.  Full series: data/strategy_product_daily.csv.
    """
    sp = attribution.attribute_products(days, forward_flags, weights_hist, scales)
    if not len(sp):
        return
    sp.to_csv(C.DATA / "strategy_product_daily.csv", index=False)
    tail = sorted(set(sp["day"]))[-n_days:]
    w = sp[sp["day"].isin(tail)]
    cells = (w.groupby(["strategy", "product"], as_index=False)["pnl"].sum()
              .sort_values("pnl"))
    worst = cells.head(n_cells)
    a(f"## Worst (strategy, product) cells, last {len(tail)} reconciled days "
      "(attributed gross CNY)")
    a("| strategy | product | " + " | ".join(d[5:] for d in tail) + " | sum |")
    a("|---|---|" + "---|" * (len(tail) + 1))
    piv = w.pivot_table(index=["strategy", "product"], columns="day",
                        values="pnl", aggfunc="sum").reindex(columns=tail).fillna(0.0)
    for _, r in worst.iterrows():
        key = (r["strategy"], r["product"])
        row = piv.loc[key] if key in piv.index else pd.Series(0.0, index=tail)
        a(f"| {r['strategy']} | {r['product']} | "
          + " | ".join(_f(row[d]) for d in tail) + f" | {_f(r['pnl'])} |")
    a("same holdings split as 'Live P&L by strategy'; summing a strategy's "
      "products reproduces its row there (trading / neither included as their "
      "own strategy). "
      "Full series: data/strategy_product_daily.csv")
    a("")


def _slippage_section(a, day: str, n_days: int = 10) -> None:
    """Execution cost from pyexec's analysis files (the exec_cost source):
    daily bps with the drift/exec split, the live-window total, and the
    per-product ranking.  drift = decision price -> send time (pipeline
    latency), exec = send time -> fill (what the chase controls).
    + = cost paid.  bps are against benchmarked notional."""
    ex = io_live.exec_summary()
    ex = ex.loc[(ex.index >= C.LIVE_START) & (ex.index <= day)] if len(ex) else ex
    a("## Slippage (+ = cost; bps vs benchmarked notional)")
    if not len(ex):
        a("no exec_summary rows in the live window")
        a("")
        return
    a("| day | lots | notional M | slip total | drift | exec | bps | unbench legs | unbench CNY |")
    a("|---|---|---|---|---|---|---|---|---|")
    for d, r in ex.tail(n_days).iterrows():
        a(f"| {d} | {r['traded_lots']:.0f} | {r['traded_notional'] / 1e6:.1f} | "
          f"{_f(r['slip_total'])} | {_f(r['slip_drift'])} | {_f(r['slip_exec'])} | "
          f"{_bps(r['slip_total'], r['slip_notional'])} | "
          f"{r['unbenchmarked_legs']:.0f} | {_f(r['exec_unbenchmarked'])} |")
    t = ex.sum(numeric_only=True)
    a(f"| live window ({len(ex)}d) | {t['traded_lots']:.0f} | "
      f"{t['traded_notional'] / 1e6:.1f} | {_f(t['slip_total'])} | "
      f"{_f(t['slip_drift'])} | {_f(t['slip_exec'])} | "
      f"{_bps(t['slip_total'], t['slip_notional'])} | "
      f"{t['unbenchmarked_legs']:.0f} | {_f(t['exec_unbenchmarked'])} |")
    a(f"exec-only bps over the window: {_bps(t['slip_exec'], t['slip_notional'])}; "
      f"benchmark coverage {100 * t['slip_notional'] / t['traded_notional']:.0f}% "
      f"of traded notional")

    pr = io_live.exec_products()
    pr = pr[(pr["date"] >= C.LIVE_START) & (pr["date"] <= day)] if len(pr) else pr
    if len(pr):
        # exec_products' slip_exec already includes the unbenchmarked legs
        # (exec-only, no decision price) while its slip_total does not, so
        # the honest per-product figure is drift + exec = the tracker's
        # exec_cost (slip_total + exec_unbenchmarked) split by product.
        g = pr.groupby("product").agg(
            days=("date", "nunique"), lots=("traded_lots", "sum"),
            notional=("traded_notional", "sum"),
            drift=("slip_drift", "sum"), exec=("slip_exec", "sum"))
        g["all_in"] = g["drift"] + g["exec"]
        g = g.reindex(g["all_in"].abs().sort_values(ascending=False).index)

        def prow(label, r, days):
            a(f"| {label} | {days} | {r['lots']:.0f} | {r['notional'] / 1e6:.1f} | "
              f"{_f(r['drift'])} | {_f(r['exec'])} | {_f(r['all_in'])} | "
              f"{_bps(r['all_in'], r['notional'])} |")

        a("")
        a("| product | days | lots | notional M | drift | exec (incl. unbench) | all-in | bps |")
        a("|---|---|---|---|---|---|---|---|")
        for prod, r in g.head(15).iterrows():
            prow(prod, r, f"{r['days']:.0f}")
        rest = g.iloc[15:]
        if len(rest):
            prow(f"other ({len(rest)})", rest.sum(numeric_only=True), "-")
        prow("all products", g.sum(numeric_only=True), "-")
        a("ranked by |all-in| over the live window (all-in = drift + exec = the "
          "bridge's exec_cost by product); product bps are vs traded notional")
    a("")


def write_report(day: str, recon: pd.DataFrame, missing: list[str],
                 missing_bucket: float, scales: pd.DataFrame,
                 attribution: pd.DataFrame, bt_series: dict[str, pd.DataFrame],
                 live_flags: dict[str, bool], alerts: list[str],
                 bt_bridge: pd.DataFrame | None = None,
                 pin_info: dict | None = None,
                 weights_hist: dict[str, dict[str, float]] | None = None,
                 forward_flags: dict[str, bool] | None = None,
                 vintages: pd.DataFrame | None = None,
                 restated: pd.Series | None = None,
                 paper: dict[str, dict] | None = None) -> None:
    weights_hist = weights_hist or {}
    forward_flags = forward_flags or {}
    md_path = C.DAILY_DIR / f"{day}.md"
    png_path = C.DAILY_DIR / f"{day}.png"

    live = recon.loc[recon.index <= day] if len(recon) else recon
    last = live.iloc[-1] if len(live) else None
    lines: list[str] = []
    a = lines.append

    reconciled_through = live.index[-1] if len(live) else "-"
    a(f"# Performance tracker - {day}   (reconciled through {reconciled_through})")
    a("")
    a("## ALERTS")
    if alerts:
        for al in alerts:
            a(f"- {al}")
    else:
        a("- none")
    a("")

    if last is not None:
        d = live.index[-1]
        regime = last.get("regime", "legacy") if hasattr(last, "get") else "legacy"
        status = ("settled" if bool(last.get("pnl_final", True))
                  else "PROVISIONAL: marked at the 16:00 close, re-marked to "
                       "settlement after the next capture")
        a(f"## Latest reconciled day ({d}, {regime} regime, {status})")
        a(f"live gross {_f(last['live_gross'])} | expected "
          f"({last.get('bt_scale', last['scale']):g} x bt {_f(last['bt_gross_fullsize'])}) = "
          f"{_f(last['expected'])} | gap {_f(last['live_gross'] - last['expected'])}")
        a(f"  exec_cost {_f(last['exec_cost'])} (slip {_f(last['slip_total'])}, "
          f"unbench {_f(last['exec_unbenchmarked'])}) | marking {_f(last['marking'])} | "
          f"bookdiff {_f(last['bookdiff_carry'] + last['bookdiff_creation'])} "
          f"(carry {_f(last['bookdiff_carry'])}, new {_f(last['bookdiff_creation'])}) | "
          f"intraday {_f(last.get('intraday_unfilled', 0.0))} | "
          f"offbook {_f(last.get('offbook_pnl', 0.0))} "
          f"({int(last.get('n_offbook', 0) or 0)} contract(s)) | "
          f"residual {_f(last['resid'])} (live re-marked to first decision, "
          f"vs the previous backtest row)")
        if last.get("bt_pending"):
            a(f"  PARTIAL: no backtest row yet for {last['bt_pending']} -- "
              f"expected excludes it; its live P&L "
              f"{_f(last.get('bt_pending_live', 0.0))} is held out of resid")
        a(f"  fees {_f(last['fees'])} | broker residual {_f(last['broker_resid'])} "
          f"-> live net {_f(last['live_net'])}")
        a("")

    if len(live):
        for col in ("intraday_unfilled", "offbook_pnl", "bt_pending_live"):
            if col not in live.columns:
                live = live.assign(**{col: 0.0})
        cum = live[["expected", "exec_cost", "marking", "bookdiff_carry",
                    "bookdiff_creation", "intraday_unfilled", "offbook_pnl",
                    "bt_pending_live", "resid", "live_gross", "fees",
                    "broker_resid", "live_net"]].sum()
        n_pending = int((live.get("bt_pending", pd.Series(dtype=str))
                         .fillna("").astype(str) != "").sum())
        a(f"## Cumulative bridge (live since {C.LIVE_START}, "
          f"{len(live)} reconciled days"
          + (f", {n_pending} with a sleeve's backtest pending" if n_pending else "")
          + ")")
        a("| expected | -exec | +marking | +bookdiff | +intraday | +offbook "
          "| +bt pending | +resid | = live gross | -fees | +broker_resid | = live net |")
        a("|---|---|---|---|---|---|---|---|---|---|---|---|")
        a(f"| {_f(cum['expected'])} | {_f(-cum['exec_cost'])} | "
          f"{_f(cum['marking'])} | "
          f"{_f(cum['bookdiff_carry'] + cum['bookdiff_creation'])} | "
          f"{_f(cum['intraday_unfilled'])} | "
          f"{_f(cum['offbook_pnl'])} | "
          f"{_f(cum['bt_pending_live'])} | "
          f"{_f(cum['resid'])} | "
          f"{_f(cum['live_gross'])} | {_f(-cum['fees'])} | "
          f"{_f(cum['broker_resid'])} | {_f(cum['live_net'])} |")
        if missing:
            a(f"missing live days excluded: {', '.join(missing)} "
              f"(expected {_f(missing_bucket)} held in bucket)")
        a("")

        a("## Stats (daily CNY pnl)")
        a("| window | days | total | sharpe | mdd | hit |")
        a("|---|---|---|---|---|---|")
        for name, p in S.windows(live["live_net"]).items():
            a(_stat_row(f"live net {name}", p))
        for name, p in S.windows(live["expected"]).items():
            a(_stat_row(f"bt scaled {name}", p))
        a("")

    _slippage_section(a, day)

    a("## Per strategy")
    a("| strategy | live? | bt 2026 pnl (full) | bt scaled+weighted (live window) | "
      "live attributed | note |")
    a("|---|---|---|---|---|---|")
    cur_w = weights_hist[max(weights_hist)] if weights_hist else {}
    forward_active = (any(bool(forward_flags.get(d)) for d in live.index)
                      if len(live) else False)
    for key, (label, source) in C.STRATEGIES.items():
        df = bt_series.get(key, pd.DataFrame())
        bt2026 = _f(df["gross_pnl"].sum()) if len(df) else "-"
        is_live = live_flags.get(key, False)
        scaled = attributed = "-"
        note = ""
        if len(live) and bt_bridge is not None and key in bt_bridge.columns:
            # bt_bridge holds per-day WEIGHTED full-size values, so this
            # column foots against the bridge's expected by construction
            aligned = bt_bridge[key].reindex(live.index).fillna(0.0)
            if aligned.abs().sum() > 0:
                scaled = _f((aligned * _bt_scale(live)).sum())
        if len(attribution) and key in attribution.columns:
            s = attribution[key].sum()
            if is_live or s:
                attributed = _f(s)
        if forward_active and key in cur_w:
            note = f"forward w={cur_w[key]:g}" + ("" if cur_w[key] else " (parked)")
        elif is_live:
            note = "legacy per-source"
        elif source:
            note = "source configured, not executing"
        else:
            note = "not shipped to execution"
        a(f"| {label} | {'yes' if is_live else 'no'} | {bt2026} | {scaled} | "
          f"{attributed} | {note} |")
    if len(attribution):
        a(f"| shared bucket | - | - | - | "
          f"{_f(attribution['shared'].sum())} | legacy days only: a contract both per-source books held |")
        a(f"| neither bucket (no target) | - | - | - | "
          f"{_f(attribution['neither'].sum())} | named by no book that day or the day before |")
        a(f"| trading bucket | - | - | - | "
          f"{_f(attribution['trading'].sum())} | forward days: live P&L minus the strategies' holdings "
          "(fills vs settlement on rebalances, lot rounding, scale changes) |")
        a("forward days: each strategy is its own previous-day weighted book x "
          "scale x the settlement-to-settlement move (holdings); legacy days "
          "remain exclusive-holder. The gap tables (attributed - expected) "
          "therefore exclude execution, which sits in trading.")
    a("")

    # Per-strategy per-DAY gaps, so a sleeve's shortfall can be judged on its
    # trailing distribution (the table above only sums the window). The full
    # long-format series goes to data/per_strategy_daily.csv.
    n_tail = 10
    if len(attribution):
        att = attribution.loc[attribution.index.isin(live.index)].fillna(0.0)
        cols = [k for k in C.STRATEGIES if k in att.columns] + [
            b for b in ("shared", "neither", "trading") if b in att.columns]
        tail = att[cols].tail(n_tail)
        a(f"## Live P&L by strategy, last {len(tail)} reconciled days "
          "(attributed gross CNY)")
        _day_table(a, tail, cols)
        a("forward days: previous-day weighted book x scale x settlement move "
          "per strategy, the rest in trading; total foots to live gross. Live-window sums: "
          "'Per strategy' above; full series: data/per_strategy_daily.csv "
          "(attributed)")
        a("")

    psd = per_strategy_daily(live, bt_bridge, attribution)
    if len(psd):
        psd.to_csv(C.DATA / "per_strategy_daily.csv", index=False)
        # NaN kept: "-" is a sleeve whose backtest row has not shipped
        gap = psd.pivot(index="day", columns="strategy", values="gap")
        cols = [k for k in C.STRATEGIES if k in gap.columns]
        tail = gap[cols].tail(n_tail)
        a(f"## Per strategy gap by day, last {len(tail)} reconciled days "
          "(live attributed - expected, CNY)")
        _day_table(a, tail, cols)
        a("full series: data/per_strategy_daily.csv (day, strategy, expected, "
          "attributed, gap); a strategy's daily total foots to expected - "
          "live_gross once the shared, neither and trading buckets are added. "
          "'-' = that sleeve's backtest row has not shipped yet (BT PENDING).")
        a("")

    if len(live):
        _product_section(a, list(live.index), n_days=n_tail)
        _strategy_product_section(a, list(live.index), forward_flags,
                                  weights_hist, live["scale"], n_days=n_tail)

    _paper_section(a, paper or {})
    _vintage_section(a, vintages if vintages is not None else pd.DataFrame(), restated)

    a("## Data health")
    if len(live):
        lr = live.iloc[-1]
        held = float(lr.get("live_gross_notional", 0.0) or 0.0)
        nb = float(lr.get("nobench_notional", 0.0) or 0.0)
        late = float(lr.get("bench_late_notional", 0.0) or 0.0)
        if held > 0:
            a(f"decision-price coverage ({live.index[-1]}): "
              f"{100 * (held - nb) / held:.0f}% of held notional benchmarked "
              f"({int(lr.get('n_nobench', 0) or 0)} contract(s) unbenchmarked); "
              f"{int(lr.get('n_bench_late', 0) or 0)} contract(s) "
              f"({100 * late / held:.0f}%) first decided after the 0900 snap, "
              f"so they straddle their own overnight leg")
        n_ob = int(lr.get("n_offbook", 0) or 0)
        if n_ob:
            a(f"off-book contracts ({live.index[-1]}): {n_ob} held that no "
              f"shipped book names -- {str(lr.get('offbook_tickers', '') or '')}"
              f"; P&L {_f(lr.get('offbook_pnl', 0.0))} taken verbatim from the "
              f"executor, kept out of marking/bookdiff/intraday and out of "
              f"the residual")
    if len(scales):
        cur = scales.dropna(subset=["scale"]).iloc[-1] if len(
            scales.dropna(subset=["scale"])) else None
        if cur is not None:
            since = scales[scales["scale"] == cur["scale"]]["date"].min()
            a(f"scale: {cur['scale']:g} (since {since})")
    if len(live) and "regime" in live.columns:
        fwd = live[live["regime"] == "forward"]
        if len(fwd):
            a(f"regime: forward (merged weighted book) since {fwd.index[0]}; "
              f"{len(fwd)} forward day(s), {len(live) - len(fwd)} legacy day(s)")
    if weights_hist:
        wd = max(weights_hist)
        w = weights_hist[wd]
        a("merge weights (" + wd + "): "
          + ", ".join(f"{k} {w.get(k, 0):g}" for k in C.STRATEGIES))
    if pin_info:
        mx = pin_info.get("max_abs", {})
        new = pin_info.get("new", {})
        div = ", ".join(
            f"{s}: {n} day(s), max {mx.get(s, 0):,.0f} CNY"
            + (f", {new[s]} NEW" if new.get(s) else "")
            for s, n in pin_info.get("divergent", {}).items())
        a(f"as-shipped pins: {pin_info.get('n_days', 0)} live day(s) pinned"
          + (f"; current series diverges from pins on {div}" if div else "")
          + ("; standing counts -- a divergence is announced as an alert once, "
             "the first run it appears, and kept here afterwards" if div else ""))
    mt = io_live.inbox_ks_summary_mtime()
    if mt:
        import datetime as dt
        a(f"inbox ks summary mtime: "
          f"{dt.datetime.fromtimestamp(mt, dt.timezone.utc):%Y-%m-%d %H:%M} UTC")
    a("")

    md_path.write_text("\n".join(lines), encoding="ascii", errors="replace")
    shutil.copyfile(md_path, C.REPORT_DIR / "latest.md")

    _plot(png_path, live, bt_series, cur_w)
    if png_path.exists():
        shutil.copyfile(png_path, C.REPORT_DIR / "latest.png")


def _plot(path, live: pd.DataFrame, bt_series: dict[str, pd.DataFrame],
          cur_w: dict[str, float] | None = None) -> None:
    if not len(live):
        return
    fig, axes = plt.subplots(3, 1, figsize=(10, 10),
                             gridspec_kw={"height_ratios": [2, 1.3, 1.3]})
    x = pd.to_datetime(live.index)

    ax = axes[0]
    ax.plot(x, live["live_gross"].cumsum(), lw=1.8, color="#2b6cb0",
            label="live gross (cum)")
    ax.plot(x, live["expected"].cumsum(), lw=1.6, color="#4a5568", ls="--",
            label="scaled backtest (cum)")
    ax.fill_between(x, live["expected"].cumsum(), live["live_gross"].cumsum(),
                    color="#c05621", alpha=0.18, label="gap")
    ax.plot(x, live["live_net"].cumsum(), lw=1.3, color="#c05621",
            label="live net (cum)")
    ax.axhline(0, color="black", lw=0.7)
    ax.set_ylabel("CNY (cum)")
    ax.set_title("Live vs scaled backtest -- cumulative since live start")
    ax.legend(fontsize=8, frameon=False)
    ax.grid(alpha=0.25)

    ax = axes[1]
    # .values everywhere: the live frame is string-date indexed, and pandas
    # would silently reindex (to all-NaN) against the datetime x otherwise.
    intraday = (live["intraday_unfilled"] if "intraday_unfilled" in live.columns
                else live["resid"] * 0.0)
    offbook = (live["offbook_pnl"] if "offbook_pnl" in live.columns
               else live["resid"] * 0.0)
    comp = {
        "-exec_cost": (-live["exec_cost"].cumsum()).values,
        "+marking": live["marking"].cumsum().values,
        "+bookdiff": (live["bookdiff_carry"] + live["bookdiff_creation"]).cumsum().values,
        "+intraday": intraday.cumsum().values,
        "+offbook": offbook.cumsum().values,
        "+resid": live["resid"].cumsum().values,
        "-fees": (-live["fees"].cumsum()).values,
    }
    if "bt_pending_live" in live.columns and live["bt_pending_live"].abs().sum():
        comp["+bt pending"] = live["bt_pending_live"].cumsum().values
    for (col, vals), colr in zip(comp.items(),
                                 ["#a33a2e", "#2f855a", "#805ad5", "#b83280",
                                  "#2c7a7b", "#9a6b1e", "#4a5568", "#d69e2e"]):
        ax.plot(x, vals, lw=1.4, label=col, color=colr)
    ax.axhline(0, color="black", lw=0.7)
    ax.set_ylabel("CNY (cum)")
    ax.set_title("Gap decomposition -- cumulative components")
    ax.legend(fontsize=8, frameon=False, ncol=3)
    ax.grid(alpha=0.25)

    ax = axes[2]
    wtotal = None
    for key, df in bt_series.items():
        w = (cur_w or {}).get(key, 0.0)
        if w and len(df):
            ws = df["gross_pnl"] * w
            wtotal = ws if wtotal is None else wtotal.add(ws, fill_value=0.0)
    if wtotal is not None and len(wtotal):
        xw = pd.to_datetime(wtotal.index)
        ax.plot(xw, wtotal.cumsum(), lw=1.4, color="#2f855a",
                label="all books at today's weights (cum, 2026; not the bridge)")
        ax.axvline(pd.Timestamp(C.LIVE_START), color="#c05621", ls=":",
                   lw=1.2, label="live start")
    ax.axhline(0, color="black", lw=0.7)
    ax.set_ylabel("CNY (cum)")
    ax.set_title("Backtest context at today's weights (2026 OOS)")
    ax.legend(fontsize=8, frameon=False)
    ax.grid(alpha=0.25)

    for ax in axes:
        for lab in ax.get_xticklabels():
            lab.set_rotation(20)
            lab.set_ha("right")
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
