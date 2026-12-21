# Weekly performance - week of 2026-12-14   (5 trading day(s), 2026-12-14 .. 2026-12-18)

- NOTE: 2026-12-18 is PROVISIONAL (16:00 close mark; re-marked to settlement by the next daily run)
- NOTE: backtest row pending on 2026-12-18: expected excludes that sleeve

## Summary
- Book: live net -43,858 (gross -28,600 vs backtest expected -28,682, gap +82); prior week net +172,207.
- Strategies: best ks_outright +20,609, worst ks_ext -54,061.
- Vs backtest: furthest below ks_ext -50,189, furthest above fund_v3 +125,841.
- Sectors: best petchem +94,575, worst energy -78,130.
- Products: best l +40,070, pp +39,355, pb +30,575; worst pg -67,900, zn -67,575, FG -42,440.
- Live-to-date: net +1,096,424 over 82 days, Sharpe 3.74, max DD -330,281, drawdown now -81,813.

## Book (CNY)
|  | week | prior week | 4 weeks | live-to-date |
|---|---|---|---|---|
| live_gross | -28,600 | +181,700 | +286,415 | +1,183,775 |
| expected | -28,682 | +182,893 | +341,505 | +1,132,760 |
| gap | +82 | -1,193 | -55,090 | +51,015 |
| exec_cost | +40,082 | +33,492 | +53,532 | +147,608 |
| fees | +15,334 | +9,524 | +37,974 | +102,835 |
| live_net | -43,858 | +172,207 | +252,725 | +1,096,424 |
gap = live gross - expected (scale x weighted as-shipped backtest); exec_cost and fees are costs (+ = paid).

## Strategies (live attributed gross, CNY, worst week first)
| strategy | week | week expected | week gap | prior week | 4 weeks | live-to-date | weight |
|---|---|---|---|---|---|---|---|
| ks_ext | -54,061 | -3,872 | -50,189 | +12,706 | -44,081 | +64,193 | 0.25 |
| china_pairs | -9,472 | -11,918 | +2,445 | -15,562 | -30,098 | +5,156 | 1.5 |
| ks_branch | -5,962 | +2,875 | -8,837 | +151,176 | +234,622 | +412,058 | 0.8 |
| agri_event | +0 | +0 | +0 | +0 | +0 | -152,798 | 0 |
| fund_v3 | +12,548 | -113,293 | +125,841 | -7,940 | +9,128 | +664,583 | 2 |
| chem_fund | +14,088 | +39,038 | -24,950 | +29,002 | +58,510 | +12,554 | 1.5 |
| fpe | +14,742 | +25,205 | -10,463 | +13,953 | +43,781 | +46,757 | 0.1 |
| stat_arb | +19,789 | +10,507 | +27,674 | +12,235 | +69,734 | +109,688 | 1 |
| ks_outright | +20,609 | +22,776 | -2,168 | +1,853 | +77,146 | +80,769 | 0.5 |
| trading/other | -40,880 | +0 | -40,880 | -15,723 | -132,328 | -59,182 | - |
| total | -28,600 | -28,682 | +82 | +181,700 | +286,415 | +1,183,775 | |
holdings attribution from the daily report: previous-day weighted book x scale x settlement move; `trading/other` is the rest of live gross (fills vs settlement on rebalances, lot rounding) so the column foots; its expected is 0, so its gap is its P&L.  A sleeve-day whose backtest row is pending is left out of expected and gap (as in the daily report).

## Sectors (live gross, CNY, worst week first)
| sector | week | prior week | 4 weeks | live-to-date | best product (week) | worst product (week) |
|---|---|---|---|---|---|---|
| energy | -78,130 | -3,460 | -76,670 | -105,780 | lu +2,370 | pg -67,900 |
| ferrous | -46,910 | -18,730 | -44,065 | +145,180 | ss +6,850 | hc -31,800 |
| chem/build | -33,180 | +36,375 | +16,835 | +112,120 | SA +18,940 | FG -42,440 |
| financial | -19,080 | +26,340 | -40,260 | +17,160 | IF -7,200 | IH -11,880 |
| nonferrous | +420 | +47,800 | +106,100 | +610,275 | pb +30,575 | zn -67,575 |
| oilseeds | +3,560 | +76,840 | +150,130 | -17,700 | y +10,500 | RM -6,380 |
| softs | +15,885 | -22,910 | +72,725 | +103,565 | sp +15,580 | CY -6,325 |
| grains/live | +34,260 | -7,610 | +33,720 | +199,230 | cs +18,570 | c +5,050 |
| petchem | +94,575 | +47,055 | +67,900 | +119,725 | l +40,070 | eb -13,350 |
| total | -28,600 | +181,700 | +286,415 | +1,183,775 | | |

### Sector x strategy, this week (attributed gross, CNY)
| sector | ks_branch | fund_v3 | china_pairs | ks_ext | chem_fund | stat_arb | fpe | ks_outright | trading | neither |
|---|---|---|---|---|---|---|---|---|---|---|
| energy | +59 | -48,792 | +0 | +4,414 | -17,418 | -11,730 | +0 | -109 | -4,554 | +0 |
| ferrous | +12,973 | -19,726 | -27,360 | +0 | +0 | -3,620 | -2,828 | +1,505 | -7,854 | +0 |
| chem/build | -8,102 | +5,828 | +0 | +0 | -13,458 | -2,790 | +0 | -2,249 | -12,409 | +0 |
| financial | +0 | +0 | +0 | -66,180 | +0 | +0 | +0 | +3,816 | +43,284 | +0 |
| nonferrous | +12,655 | +8,328 | +2,685 | +3,274 | +0 | -10,956 | +16,495 | -2,546 | -29,515 | +0 |
| oilseeds | -35,173 | +42,160 | +20,436 | +0 | +0 | +16,368 | -8,998 | -11,055 | -20,178 | +0 |
| softs | +11,232 | +5,820 | -2,100 | +2,701 | +510 | -4,816 | +10,073 | +612 | -8,148 | +0 |
| grains/live | +11,421 | +14,056 | +1,947 | +0 | +0 | +432 | +0 | +6,985 | -581 | +0 |
| petchem | -11,026 | +4,874 | -5,080 | +1,730 | +44,454 | +36,901 | +0 | +23,649 | -716 | -210 |

## Products: 5 worst and 5 best this week (live gross, CNY)
| product | week | prior week | 4 weeks | live-to-date | sector | main driver (week) |
|---|---|---|---|---|---|---|
| pg | -67,900 | +220 | -81,900 | -92,020 | energy | fund_v3 (-40,320) |
| zn | -67,575 | +5,400 | -54,250 | +1,475 | nonferrous | fund_v3 (-59,620) |
| FG | -42,440 | +39,500 | -12,680 | +61,200 | chem/build | stat_arb (-13,992) |
| hc | -31,800 | -8,720 | +10,990 | -53,890 | ferrous | china_pairs (-20,520) |
| j | -15,250 | -12,000 | +80,800 | +95,700 | ferrous | stat_arb (-10,790) |
| l | +40,070 | +8,480 | +131,275 | +200,485 | petchem | stat_arb (+38,987) |
| pp | +39,355 | +14,910 | -16,160 | -135,950 | petchem | china_pairs (+19,737) |
| pb | +30,575 | -37,250 | -18,150 | +39,075 | nonferrous | fund_v3 (+37,940) |
| TA | +30,480 | -7,990 | +14,630 | -65,580 | petchem | chem_fund (+36,441) |
| al | +22,775 | +60,700 | +84,175 | +356,875 | nonferrous | fund_v3 (+17,720) |
main driver = the strategy with the largest contribution in the product's direction this week. Daily detail: reports/daily/.

