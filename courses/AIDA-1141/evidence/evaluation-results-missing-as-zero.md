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
dca_exp     candidate  0.0143          0.1416
lstm        candidate  0.0169          0.1332
```

## Flagging

```
                           role  hits  flagged  all_hits     n  precision  base_rate  lift
method     threshold                                                                      
random     0.2         baseline   289     1388      1382  6929      0.208      0.042  4.99
           0.3         baseline   175     1388       870  6929      0.126      0.025  4.99
           0.4         baseline   110     1388       566  6929      0.079      0.016  4.99
last_month 0.2         baseline   435     1388      1382  6929      0.313      0.063  4.99
           0.3         baseline   299     1388       870  6929      0.215      0.043  4.99
           0.4         baseline   215     1388       566  6929      0.155      0.031  4.99
trend6     0.2         baseline   280     1388      1382  6929      0.202      0.040  4.99
           0.3         baseline   199     1388       870  6929      0.143      0.029  4.99
           0.4         baseline   138     1388       566  6929      0.099      0.020  4.99
dca_exp    0.2        candidate   533     1388      1382  6929      0.384      0.077  4.99
           0.3        candidate   377     1388       870  6929      0.272      0.054  4.99
           0.4        candidate   263     1388       566  6929      0.189      0.038  4.99
lstm       0.2        candidate   464     1388      1382  6929      0.334      0.067  4.99
           0.3        candidate   305     1388       870  6929      0.220      0.044  4.99
           0.4        candidate   203     1388       566  6929      0.146      0.029  4.99
```

## Lift per window (20% drop)

```
method   random  last_month  trend6  dca_exp  lstm
cutoff                                            
2025-12    1.07        1.59    1.17     2.06  1.62
2026-03    1.06        1.63    0.92     1.90  1.78
2026-06    1.00        1.49    0.96     1.82  1.60
```

## By battery size (20% drop)

```
                       flagged  hits  n_class  all_hits  precision  base_rate  lift
method     size_class                                                              
random     small           482   108     2309       474      0.224      0.047  4.79
           medium          442    77     2309       414      0.174      0.033  5.22
           large           464   104     2311       494      0.224      0.045  4.98
last_month small           571   169     2309       474      0.296      0.073  4.04
           medium          398   115     2309       414      0.289      0.050  5.80
           large           419   151     2311       494      0.360      0.065  5.52
trend6     small           607   123     2309       474      0.203      0.053  3.80
           medium          401    63     2309       414      0.157      0.027  5.76
           large           380    94     2311       494      0.247      0.041  6.08
dca_exp    small           535   199     2309       474      0.372      0.086  4.32
           medium          417   152     2309       414      0.365      0.066  5.54
           large           436   182     2311       494      0.417      0.079  5.30
lstm       small           491   149     2309       474      0.303      0.065  4.70
           medium          432   142     2309       414      0.329      0.061  5.34
           large           465   173     2311       494      0.372      0.075  4.97
```

## Windows

- 2025-12: 2341 batteries evaluated, 216 with missing future months
- 2026-03: 2296 batteries evaluated, 156 with missing future months
- 2026-06: 2292 batteries evaluated, 139 with missing future months
