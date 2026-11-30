# Evaluation results

Test start 2026-01, horizon 3 months, batteries with missing future months excluded.

Baselines are the simple reference points; candidates are the methods tested against them.

## Forecast error

```
                 role     mae  median_rel_err
method                                       
last_month   baseline  0.0130          0.1265
mean_last3   baseline  0.0117          0.1077
trend6       baseline  0.0164          0.1682
dca_exp     candidate  0.0127          0.1296
lstm        candidate  0.0140          0.1275
```

## Flagging

```
                           role  hits  flagged  all_hits     n  precision  base_rate  lift
method     threshold                                                                      
random     0.2         baseline   216     1284       975  6418      0.168      0.034   5.0
           0.3         baseline   102     1284       490  6418      0.079      0.016   5.0
           0.4         baseline    47     1284       247  6418      0.037      0.007   5.0
last_month 0.2         baseline   327     1284       975  6418      0.255      0.051   5.0
           0.3         baseline   192     1284       490  6418      0.150      0.030   5.0
           0.4         baseline   116     1284       247  6418      0.090      0.018   5.0
trend6     0.2         baseline   184     1284       975  6418      0.143      0.029   5.0
           0.3         baseline   108     1284       490  6418      0.084      0.017   5.0
           0.4         baseline    60     1284       247  6418      0.047      0.009   5.0
dca_exp    0.2        candidate   412     1284       975  6418      0.321      0.064   5.0
           0.3        candidate   256     1284       490  6418      0.199      0.040   5.0
           0.4        candidate   151     1284       247  6418      0.118      0.024   5.0
lstm       0.2        candidate   344     1284       975  6418      0.268      0.054   5.0
           0.3        candidate   194     1284       490  6418      0.151      0.030   5.0
           0.4        candidate   104     1284       247  6418      0.081      0.016   5.0
```

## Lift per window (20% drop)

```
method   random  last_month  trend6  dca_exp  lstm
cutoff                                            
2025-12    1.17        1.80    1.07     2.39  1.73
2026-03    0.98        1.63    0.87     2.01  1.83
2026-06    1.22        1.63    0.93     2.01  1.71
```

## By battery size (20% drop)

```
                       flagged  hits  n_class  all_hits  precision  base_rate  lift
method     size_class                                                              
random     small           417    66     2139       334      0.158      0.031  5.13
           medium          453    69     2138       279      0.152      0.032  4.72
           large           414    81     2141       362      0.196      0.038  5.17
last_month small           511   125     2139       334      0.245      0.058  4.19
           medium          384    83     2138       279      0.216      0.039  5.57
           large           389   119     2141       362      0.306      0.056  5.50
trend6     small           540    72     2139       334      0.133      0.034  3.96
           medium          385    40     2138       279      0.104      0.019  5.55
           large           359    72     2141       362      0.201      0.034  5.96
dca_exp    small           494   157     2139       334      0.318      0.073  4.33
           medium          372   105     2138       279      0.282      0.049  5.75
           large           418   150     2141       362      0.359      0.070  5.12
lstm       small           467   117     2139       334      0.251      0.055  4.58
           medium          395    99     2138       279      0.251      0.046  5.41
           large           422   128     2141       362      0.303      0.060  5.07
```

## Windows

- 2025-12: 2125 batteries evaluated, 216 with missing future months
- 2026-03: 2140 batteries evaluated, 156 with missing future months
- 2026-06: 2153 batteries evaluated, 139 with missing future months
