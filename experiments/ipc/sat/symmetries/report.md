# Benchmark report

2026-12-04 11:02 — experiments/ipc/sat/symmetries/results.csv

637 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, abs-lama-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     172 (27.0%)  186 (29.2%)  438 (68.8%)  571 (89.6%)  585 (91.8%)  454 (71.3%)  257 (40.3%)
Timeouts                        445 (69.9%)  436 (68.4%)  134 (21.0%)    50 (7.8%)    48 (7.5%)  119 (18.7%)  214 (33.6%)
Out of memory                     19 (3.0%)    14 (2.2%)    63 (9.9%)    14 (2.2%)     1 (0.2%)    62 (9.7%)  157 (24.6%)
Others                             1 (0.2%)     1 (0.2%)     2 (0.3%)     2 (0.3%)     3 (0.5%)     2 (0.3%)     9 (1.4%)
Total problems                          637          637          637          637          637          637          637
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     166          166          434          434          449          449
Faster                          124 (74.7%)   42 (25.3%)    22 (5.1%)  412 (94.9%)  415 (92.4%)    34 (7.6%)
Found when the other did not              6           20            4          137          136            5
Median runtime                       5.27 s       5.46 s       6.19 s       2.55 s       2.68 s       6.45 s
Total runtime                   13,361.13 s  13,641.32 s  19,551.54 s   7,900.05 s  16,350.02 s  22,028.89 s
Shorter plan                     59 (35.5%)   22 (13.3%)   72 (16.6%)  129 (29.7%)  126 (28.1%)   72 (16.0%)
Same plan length                 85 (51.2%)   85 (51.2%)  233 (53.7%)  233 (53.7%)  251 (55.9%)  251 (55.9%)
Median plan length                       16           16           52         48.5           49           52
Total plan length                     3,849        4,489       34,281       32,703       34,132       35,744
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Abstract search                   397 (91%)     28 (21%)     27 (23%)
Guided concrete search              24 (6%)     99 (74%)     86 (72%)
Unguided concrete search            15 (3%)       7 (5%)       6 (5%)
Total                                   436          134          119
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Refined directly                  157 (84%)    418 (95%)    433 (95%)
Refined, some actions off          26 (14%)      14 (3%)      15 (3%)
Solved above the abstract plan       3 (2%)       6 (1%)       6 (1%)
Total                                   186          438          454
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
None                               56 (31%)    115 (27%)    117 (26%)
1 to 4                             72 (39%)    212 (49%)    223 (50%)
5 to 9                             25 (14%)      35 (8%)      36 (8%)
10 to 19                            10 (5%)     42 (10%)      41 (9%)
20 or more                         20 (11%)      28 (6%)      31 (7%)
Total                                   183          432          448
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ     LAMAᵅ      LAMA     LAMA+    LAMA+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
agricola-sat18-strips (20)           0         0        12        12        11        13         5
airport (50)                        16        16        34        34        34        34        19
barman-sat11-strips (20)             0         0         0        20        20         0         0
barman-sat14-strips (20)             0         0         0        20        20         1         0
childsnack-sat14-strips (20)         0         1         8         6        19        20         0
depot (9)                            2         3         6         8         9         6         4
driverlog (14)                       8         9        14        14        14        14        11
elevators-sat08-strips (15)          0         0         9        15        15         8         5
elevators-sat11-strips (9)           0         0         0         9         9         0         0
gripper (20)                         4         5         5        20        20         5        20
hiking-sat14-strips (20)             2         7        15        20        20        16         2
logistics00 (19)                    10         9        19        19        19        19        15
logistics98 (31)                     4         6        26        31        31        27         2
miconic (11)                         2         3        11        11        11        11        11
movie (30)                          30        30        30        30        30        30        30
mprime (21)                         21        21        21        21        21        21        10
mystery (17)                        10        10        10        10        10        10         5
nomystery-sat11-strips (14)          4         4        10         9         9        10         6
openstacks-sat08-strips (29)         4         5        23        29        29        23        29
openstacks-sat11-strips (5)          0         0         0         5         5         0         4
openstacks-sat14-strips (12)         0         0         0        12        12         0         8
parcprinter-08-strips (10)           3         3        10        10        10        10         2
parcprinter-sat11-strips (3)         0         0         3         3         3         3         0
pipesworld-notankage (36)           17        17        21        29        30        22        12
pipesworld-tankage (47)             10        14        40        40        40        40        15
quantum-layout-sat23-strips (7)         3         2         7         7         7         7         0
satellite (34)                       8         5        29        34        34        29         6
sokoban-sat08-strips (30)            4         4        29        29        29        29        13
tpp (29)                             5         7        14        29        29        14        11
transport-sat08-strips (2)           1         1         1         2         2         1         1
transport-sat11-strips (1)           0         0         0         1         1         0         0
woodworking-sat08-strips (11)         0         0        10        11        11        10         3
woodworking-sat11-strips (8)         0         0         8         8         8         8         0
zenotravel (13)                      4         4        13        13        13        13         8
Total (637)                        172       186       438       571       585       454       257
```
