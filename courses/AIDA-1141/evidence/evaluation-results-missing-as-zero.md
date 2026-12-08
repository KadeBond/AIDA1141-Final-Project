# Evaluation results

Test start 2026-01, horizon 3 months, missing months counted as zero.

Baselines are the simple reference points; candidates are the methods tested against them.

## Forecast error

```
                 role     mae  median_rel_err
method                                       
last_month   baseline  0.0214          0.1376
mean_last3   baseline  0.0161          0.1200
trend6       baseline  0.0234          0.1812
dca_exp     candidate  0.0134          0.1272
lstm        candidate  0.0177          0.1396
```

## Flagging

```
                           role  hits  flagged  all_hits     n  precision  base_rate  lift
method     threshold                                                                      
random     0.2         baseline   289     1388      1382  6929      0.208      0.199  1.04
           0.3         baseline   175     1388       870  6929      0.126      0.126  1.00
           0.4         baseline   110     1388       566  6929      0.079      0.082  0.97
last_month 0.2         baseline   435     1388      1382  6929      0.313      0.199  1.57
           0.3         baseline   299     1388       870  6929      0.215      0.126  1.72
           0.4         baseline   215     1388       566  6929      0.155      0.082  1.90
trend6     0.2         baseline   280     1388      1382  6929      0.202      0.199  1.01
           0.3         baseline   199     1388       870  6929      0.143      0.126  1.14
           0.4         baseline   138     1388       566  6929      0.099      0.082  1.22
dca_exp    0.2        candidate   535     1388      1382  6929      0.385      0.199  1.93
           0.3        candidate   390     1388       870  6929      0.281      0.126  2.24
           0.4        candidate   274     1388       566  6929      0.197      0.082  2.42
lstm       0.2        candidate   452     1388      1382  6929      0.326      0.199  1.63
           0.3        candidate   294     1388       870  6929      0.212      0.126  1.69
           0.4        candidate   191     1388       566  6929      0.138      0.082  1.68
```

## Lift per window (20% drop)

```
method   random  last_month  trend6  dca_exp  lstm
cutoff                                            
2025-12    1.07        1.59    1.17     2.03  1.59
2026-03    1.06        1.63    0.92     1.99  1.72
2026-06    1.00        1.49    0.96     1.77  1.58
```

## By battery size (20% drop)

```
                       flagged  hits  n_class  all_hits  precision  base_rate  lift
method     size_class                                                              
random     small           482   108     2309       474      0.224      0.205  1.09
           medium          442    77     2309       414      0.174      0.179  0.97
           large           464   104     2311       494      0.224      0.214  1.05
last_month small           571   169     2309       474      0.296      0.205  1.44
           medium          398   115     2309       414      0.289      0.179  1.61
           large           419   151     2311       494      0.360      0.214  1.69
trend6     small           607   123     2309       474      0.203      0.205  0.99
           medium          401    63     2309       414      0.157      0.179  0.88
           large           380    94     2311       494      0.247      0.214  1.16
dca_exp    small           544   190     2309       474      0.349      0.205  1.70
           medium          393   151     2309       414      0.384      0.179  2.14
           large           451   194     2311       494      0.430      0.214  2.01
lstm       small           493   147     2309       474      0.298      0.205  1.45
           medium          433   138     2309       414      0.319      0.179  1.78
           large           462   167     2311       494      0.361      0.214  1.69
```

## Windows

- 2025-12: 2341 batteries evaluated, 216 with missing future months
- 2026-03: 2296 batteries evaluated, 156 with missing future months
- 2026-06: 2292 batteries evaluated, 139 with missing future months
