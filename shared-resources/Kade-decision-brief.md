# Decision brief

**For:** a production engineer or field consultant deciding which single-well oil batteries to
review first.
**Question:** can public production data help choose which batteries to look at first, better
than simple rules?

## Recommendation

Use the decline-curve forecast to **order a review list**, not to decide what to do about any
battery. Each quarter, review the 20% of batteries with the largest predicted drop first. Treat a
flag as a reason to look, and check the battery (recent hours, repairs, operator records) before
acting. Use the **rank** of a battery, not the predicted size of its drop.

## Evidence

Tested on three 3-month windows in 2026, using only earlier months to forecast. About 2,100 to
2,350 batteries were evaluated per window.

| Of the batteries flagged (top 20%), the share that dropped by | 20% or more | 30% or more | 40% or more |
|---|---|---|---|
| Decline curve | 32.2% | 20.5% | 12.1% |
| LSTM neural network | 26.8% | 15.1% | 8.1% |
| Repeat last month | 25.5% | 15.0% | 9.0% |
| Random review | 16.8% | 7.9% | 3.7% |
| All batteries (chance) | 15.2% | 7.6% | 3.8% |

- The decline curve found about two to three times as many large drops as reviewing at random,
  and it led in every test window and in small, medium and large batteries.
- It still held up when batteries that stop reporting were counted as zero output (38.5% against
  19.9% for all batteries at a 20% drop).
- The LSTM was no better than repeating last month and did not beat the decline curve.

## What this means in practice

About one in three flagged batteries really dropped by 20% or more over the next quarter,
compared with about one in seven by chance. So **about two in three flagged batteries did not
drop that much.** A reviewer should expect many flags to turn out fine.

## Limitations and risks

- Only three test windows, all in 2026, on the same batteries. Performance in other periods is
  unknown.
- The model sees only past production. It cannot see repairs, equipment changes, prices, or why a
  battery changed.
- "Drop" means a lower rate per hour. A temporary shut-in or restart can look like a decline.
- The size of a predicted drop was not checked against the size of the actual drop, so the
  forecast is only used to rank batteries.
- Results cover single-well oil batteries only, not multiwell batteries or oil sands.
- The decline curve was chosen after seeing the 2026 results, so its advantage may be somewhat
  optimistic.

## Conditions for use

See `Kade-responsible-use.md`. In short: a person reviews every flag, no action is taken because
of a flag alone, the method is re-checked on new months before it is relied on again, and use
stops if the share of flags that turn out to be real falls toward chance (about 15%).

## Next steps if this were taken further

Test more windows and other years, add well context (formation, drilling type) once wells can be
linked to batteries, and track how often flags turn out to be real.
