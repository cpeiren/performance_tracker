"""Window alignment of the bridge (fixed 2026-09-08, FAIL 4 of the daily
health check).

A backtest row D is the 09:00(D) -> 09:00(D+1) window; a live day is
settle(D-1) -> settle(D).  With the marking benchmark at each contract's
FIRST decision of the day, ``live - marking`` equals the 09:00(D-1) ->
09:00(D) window, which is backtest row D-1 -- so for a held book the
residual is zero by construction.  Before the fix (bench = last decision,
row = D) the whole overnight leg sat in the residual: 2026-09-04 printed
-85,775 on a -18,290 live day, all of it the Friday-13:30 -> Monday-09:00
leg that the backtest booked on Friday and the account earned on Monday.

Everything live is faked through io_live / intraday so nothing reads the box.
"""
from __future__ import annotations

import os
import sys

import pandas as pd
import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("TRACKER_CNEXEC", os.path.join(ROOT, "tests", "_no_cnexec"))

import config as C  # noqa: E402
from tracker import intraday as intr  # noqa: E402
from tracker import io_live  # noqa: E402
from tracker import reconcile as R  # noqa: E402

D1, D2, D3 = "2026-09-03", "2026-09-04", "2026-09-07"
T = "rb2701"
LOTS, MULT = 10.0, 10.0
# first decision (09:00) and settle per day; D3 opens far from D2's settle
OPEN = {D1: 100.0, D2: 105.0, D3: 120.0}
SETTLE = {D1: 103.0, D2: 101.0, D3: 118.0}


def _full(_day, _forward):
    return {T: LOTS}


def _state(day):
    return {"positions": {T: {"net": LOTS, "multiplier": MULT, "settle": SETTLE[day]}},
            "marks": {T: {"settle": SETTLE[day]}}}


def _live_gross(day, prev):
    return LOTS * MULT * (SETTLE[day] - SETTLE[prev])


@pytest.fixture
def fake_live(monkeypatch):
    monkeypatch.setattr(io_live, "state", _state)
    monkeypatch.setattr(io_live, "bench_prices", lambda day: {T: OPEN[day]})
    monkeypatch.setattr(io_live, "fullsize_book_for_bridge", _full)
    summ = pd.DataFrame({"gross": [_live_gross(D2, D1), _live_gross(D3, D2)],
                         "fees": [0.0, 0.0], "aggregate": [0.0, 0.0]},
                        index=[D2, D3])
    monkeypatch.setattr(io_live, "daily_summary", lambda: summ)
    monkeypatch.setattr(io_live, "exec_summary", lambda: pd.DataFrame())
    monkeypatch.setattr(intr, "unfilled_between_snaps",
                        lambda *a, **k: (0.0, {"n_runs_used": 0, "n_unpriced": 0}))


def _bt_window_row(day, nxt):
    """Backtest row for `day`: the shipped book from 09:00(day) to 09:00(next)."""
    return LOTS * MULT * (OPEN[nxt] - OPEN[day])


def test_held_book_has_zero_residual_with_previous_row(fake_live):
    """Live day D3 (settle D2 -> settle D3) is explained by backtest row D2
    (09:00 D2 -> 09:00 D3) once live is re-marked to first decision."""
    rec = R.bridge_day(D3, D2, 1.0, _bt_window_row(D2, D3), forward=True, prev_forward=True)
    assert rec["marking"] == pytest.approx(
        LOTS * MULT * ((SETTLE[D3] - OPEN[D3]) - (SETTLE[D2] - OPEN[D2])))
    assert rec["resid"] == pytest.approx(0.0)


def test_same_day_row_leaves_the_overnight_leg_in_resid(fake_live):
    """The pre-fix pairing (row D explains live D) is off by exactly the
    difference of the two overnight legs -- the 2026-09-04 signature."""
    # emulate a next-day open for the D3 row: any value != the D2 row shows up 1:1
    fake_next_open = 130.0
    row_d3 = LOTS * MULT * (fake_next_open - OPEN[D3])
    rec = R.bridge_day(D3, D2, 1.0, row_d3, forward=True, prev_forward=True)
    assert rec["resid"] == pytest.approx(_bt_window_row(D2, D3) - row_d3)


def test_weighted_bt_lags_all_but_stat_arb(monkeypatch):
    days = ["2026-09-01", "2026-09-02", "2026-09-03"]
    bt = pd.DataFrame({"ks_branch": [10.0, 20.0, 30.0], "stat_arb": [1.0, 2.0, 3.0]},
                      index=days)
    bt.index.name = "date"
    monkeypatch.setattr(C, "LIVE_START", "2026-09-01")
    w = {d: {"ks_branch": 0.8, "stat_arb": 1.0} for d in days}
    fwd = {d: True for d in days}
    out, problems, incomplete = R.weighted_bt(bt, fwd, w)
    assert problems == []
    # day 2 explained by ks_branch row 1 (lag 1) and stat_arb row 2 (lag 0)
    assert out.at["2026-09-02", "ks_branch"] == pytest.approx(0.8 * 10.0)
    assert out.at["2026-09-02", "stat_arb"] == pytest.approx(2.0)
    assert out.at["2026-09-03", "ks_branch"] == pytest.approx(0.8 * 20.0)
    # the first live day has no previous ks_branch row: unknown, not zeroed
    assert incomplete == {"2026-09-01": ["ks_branch"]}
    assert pd.isna(out.at["2026-09-01", "ks_branch"])
    assert out.at["2026-09-01", "stat_arb"] == pytest.approx(1.0)


def test_pending_sleeve_does_not_hold_the_day_out(fake_live):
    """2026-09-24..29: stat_arb's ledger stalled at 09-23 and the tracker
    froze there.  The day must still bridge, on the sleeves that shipped."""
    bt_w = pd.DataFrame({"ks_branch": [_bt_window_row(D1, D2), _bt_window_row(D2, D3)],
                         "stat_arb": [0.0, float("nan")]}, index=[D2, D3])
    scales = pd.Series(1.0, index=[D2, D3])
    fwd = {D2: True, D3: True}
    recon, missing, pending = R.bridge_all(bt_w, scales, fwd, {D3: ["stat_arb"]})
    assert list(recon.index) == [D2, D3]
    assert pending == [D3]
    assert recon.at[D3, "bt_pending"] == "stat_arb"
    assert recon.at[D2, "bt_pending"] == ""
    assert recon.at[D3, "expected"] == pytest.approx(_bt_window_row(D2, D3))


def test_peel_pending_moves_sleeve_pnl_out_of_resid_and_keeps_identity():
    recon = pd.DataFrame({"resid": [5.0, 40.0], "bt_pending": ["", "stat_arb china_pairs"]},
                         index=[D2, D3])
    attr = pd.DataFrame({"stat_arb": [7.0, 30.0], "china_pairs": [1.0, 4.0],
                         "ks_branch": [9.0, 9.0]}, index=[D2, D3])
    out = R.peel_pending(recon, attr)
    assert out.at[D2, "bt_pending_live"] == 0.0 and out.at[D2, "resid"] == 5.0
    assert out.at[D3, "bt_pending_live"] == pytest.approx(34.0)
    assert out.at[D3, "resid"] == pytest.approx(6.0)
    assert (out["resid"] + out["bt_pending_live"]).tolist() == pytest.approx(
        (recon["resid"]).tolist())


def test_bench_prices_take_the_earliest_snap_per_ticker(monkeypatch):
    sets = {"0900": {"rb2701": 100.0}, "0930": {"rb2701": 101.0, "IF2609": 4500.0},
            "1330": {"rb2701": 103.0, "IF2609": 4510.0, "MA701": 2900.0}}

    def fake_snap(day, snap, source="ks"):
        return sets.get(snap) if source == C.FORWARD_SOURCE else None
    monkeypatch.setattr(io_live, "snap_prices", fake_snap)
    monkeypatch.setattr(io_live, "fund_prices", lambda day: {"MA701": 2890.0, "CF701": 16800.0})
    b = io_live.bench_prices("2026-09-04")
    assert b == {"rb2701": 100.0, "IF2609": 4500.0, "MA701": 2900.0, "CF701": 16800.0}


def test_prior_day_weights_price_entry_days_from_the_gate_on(monkeypatch):
    days = ["2026-11-09", "2026-11-10", "2026-11-11", "2026-11-12"]
    bt = pd.DataFrame({"ks_branch": [10.0, 20.0, 30.0, 40.0], "fpe": [1.0, 2.0, 3.0, 4.0],
                       "ks_outright": [5.0, 6.0, 7.0, 8.0]}, index=days)
    bt.index.name = "date"
    monkeypatch.setattr(C, "LIVE_START", "2026-11-10")
    monkeypatch.setattr(C, "PRIOR_DAY_WEIGHTS_FROM", "2026-11-11")
    before = {"ks_branch": 0.8}
    after = {"ks_branch": 0.8, "fpe": 0.1, "ks_outright": 0.5}
    w = {"2026-11-09": before, "2026-11-10": before, "2026-11-11": after, "2026-11-12": after}
    out, problems, incomplete = R.weighted_bt(bt, {d: True for d in days}, w)
    assert problems == [] and incomplete == {}
    # entry day: the books were not held over the row that explains it
    assert out.at["2026-11-11", "fpe"] == 0.0
    assert out.at["2026-11-11", "ks_outright"] == 0.0
    assert out.at["2026-11-11", "ks_branch"] == pytest.approx(0.8 * 20.0)
    # next day: fpe row of that day (lag 0), ks_outright the row before (lag 1)
    assert out.at["2026-11-12", "fpe"] == pytest.approx(0.1 * 4.0)
    assert out.at["2026-11-12", "ks_outright"] == pytest.approx(0.5 * 7.0)


def test_days_before_the_gate_keep_the_same_day_weight(monkeypatch):
    days = ["2026-10-30", "2026-11-02", "2026-11-03"]
    bt = pd.DataFrame({"agri_event": [10.0, 20.0, 30.0]}, index=days)
    bt.index.name = "date"
    monkeypatch.setattr(C, "LIVE_START", "2026-10-30")
    monkeypatch.setattr(C, "PRIOR_DAY_WEIGHTS_FROM", "2026-11-11")
    w = {"2026-10-30": {"agri_event": 1.0}, "2026-11-02": {"agri_event": 0.0}, "2026-11-03": {"agri_event": 0.0}}
    out, _, _ = R.weighted_bt(bt, {d: True for d in days}, w)
    assert out.at["2026-11-02", "agri_event"] == 0.0              # as reported at the time


def test_bt_scale_is_the_scale_of_the_book_that_earned_the_row():
    """2026-12-15: scale stepped 1.0 -> 1.6.  Row D-1 (09:00 D-1 -> 09:00 D)
    was earned by the 1.0 book, so expected on D is priced at 1.0."""
    scales = pd.Series({"2026-12-11": 1.0, "2026-12-14": 1.0, "2026-12-15": 1.6})
    assert R.bt_scale_for("2026-12-15", scales) == 1.0
    assert R.bt_scale_for("2026-12-16", scales) == 1.6
    # first day: nothing earlier, its own scale
    assert R.bt_scale_for("2026-12-11", scales) == 1.0
    # a NaN scale day never defines the earning book; a carried-forward
    # missing day (no live state, scale still recorded) does
    scales2 = pd.Series({"2026-08-27": 0.2, "2026-08-28": float("nan"), "2026-08-31": 0.5})
    assert R.bt_scale_for("2026-08-31", scales2) == 0.2
    scales3 = pd.Series({"2026-08-27": 0.2, "2026-08-28": 0.3, "2026-08-31": 0.5})
    assert R.bt_scale_for("2026-08-31", scales3) == 0.3


def test_scale_change_day_prices_expected_at_previous_scale(fake_live):
    bt_w = pd.DataFrame({"ks_branch": [_bt_window_row(D1, D2), _bt_window_row(D2, D3)]},
                        index=[D2, D3])
    scales = pd.Series({D2: 1.0, D3: 1.6})
    recon, _, _ = R.bridge_all(bt_w, scales, {D2: True, D3: True}, {})
    assert recon.at[D3, "scale"] == 1.6
    assert recon.at[D3, "bt_scale"] == 1.0
    assert recon.at[D3, "expected"] == pytest.approx(1.0 * _bt_window_row(D2, D3))
