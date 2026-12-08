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
dca_exp     candidate  0.0115          0.1152
lstm        candidate  0.0140          0.1275
```

## Flagging

```
                           role  hits  flagged  all_hits     n  precision  base_rate  lift
method     threshold                                                                      
random     0.2         baseline   216     1284       975  6418      0.168      0.152  1.11
           0.3         baseline   102     1284       490  6418      0.079      0.076  1.04
           0.4         baseline    47     1284       247  6418      0.037      0.038  0.95
last_month 0.2         baseline   327     1284       975  6418      0.255      0.152  1.68
           0.3         baseline   192     1284       490  6418      0.150      0.076  1.96
           0.4         baseline   116     1284       247  6418      0.090      0.038  2.35
trend6     0.2         baseline   184     1284       975  6418      0.143      0.152  0.94
           0.3         baseline   108     1284       490  6418      0.084      0.076  1.10
           0.4         baseline    60     1284       247  6418      0.047      0.038  1.21
dca_exp    0.2        candidate   414     1284       975  6418      0.322      0.152  2.12
           0.3        candidate   263     1284       490  6418      0.205      0.076  2.68
           0.4        candidate   156     1284       247  6418      0.121      0.038  3.16
lstm       0.2        candidate   344     1284       975  6418      0.268      0.152  1.76
           0.3        candidate   194     1284       490  6418      0.151      0.076  1.98
           0.4        candidate   104     1284       247  6418      0.081      0.038  2.10
```

## Lift per window (20% drop)

```
method   random  last_month  trend6  dca_exp  lstm
cutoff                                            
2025-12    1.17        1.80    1.07     2.29  1.73
2026-03    0.98        1.63    0.87     2.10  1.83
2026-06    1.22        1.63    0.93     2.01  1.71
```

## By battery size (20% drop)

```
                       flagged  hits  n_class  all_hits  precision  base_rate  lift
method     size_class                                                              
random     small           417    66     2139       334      0.158      0.156  1.01
           medium          453    69     2138       279      0.152      0.130  1.17
           large           414    81     2141       362      0.196      0.169  1.16
last_month small           511   125     2139       334      0.245      0.156  1.57
           medium          384    83     2138       279      0.216      0.130  1.66
           large           389   119     2141       362      0.306      0.169  1.81
trend6     small           540    72     2139       334      0.133      0.156  0.85
           medium          385    40     2138       279      0.104      0.130  0.80
           large           359    72     2141       362      0.201      0.169  1.19
dca_exp    small           502   149     2139       334      0.297      0.156  1.90
           medium          356   103     2138       279      0.289      0.130  2.22
           large           426   162     2141       362      0.380      0.169  2.25
lstm       small           467   117     2139       334      0.251      0.156  1.60
           medium          395    99     2138       279      0.251      0.130  1.92
           large           422   128     2141       362      0.303      0.169  1.79
```

## Windows

- 2025-12: 2125 batteries evaluated, 216 with missing future months
- 2026-03: 2140 batteries evaluated, 156 with missing future months
- 2026-06: 2153 batteries evaluated, 139 with missing future months
