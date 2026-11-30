# Benchmark report

2026-11-30 15:53 — experiments/ipc/sat/symmetries/results.csv

677 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, abs-lama-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     173 (25.6%)  187 (27.6%)  466 (68.8%)  610 (90.1%)  624 (92.2%)  481 (71.0%)  271 (40.0%)
Timeouts                        484 (71.5%)  475 (70.2%)  137 (20.2%)    51 (7.5%)    49 (7.2%)  123 (18.2%)  235 (34.7%)
Out of memory                     19 (2.8%)    14 (2.1%)   72 (10.6%)    14 (2.1%)     1 (0.1%)   71 (10.5%)  162 (23.9%)
Others                             1 (0.1%)     1 (0.1%)     2 (0.3%)     2 (0.3%)     3 (0.4%)     2 (0.3%)     9 (1.3%)
Total problems                          677          677          677          677          677          677          677
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     167          167          462          462          476          476
Faster                          125 (74.9%)   42 (25.1%)    22 (4.8%)  440 (95.2%)  442 (92.9%)    34 (7.1%)
Found when the other did not              6           20            4          148          148            5
Median runtime                       5.32 s       5.52 s       6.62 s       2.63 s       2.76 s       6.83 s
Total runtime                   14,454.74 s  14,827.69 s  23,293.20 s   9,268.71 s  16,842.84 s  23,230.36 s
Shorter plan                     59 (35.3%)   22 (13.2%)   76 (16.5%)  132 (28.6%)  128 (26.9%)   76 (16.0%)
Same plan length                 86 (51.5%)   86 (51.5%)  254 (55.0%)  254 (55.0%)  272 (57.1%)  272 (57.1%)
Median plan length                       16           16           56           53           54           58
Total plan length                     4,332        4,972       41,372       39,629       40,859       42,539
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Abstract search                   436 (92%)     29 (21%)     28 (23%)
Guided concrete search              24 (5%)    101 (74%)     89 (72%)
Unguided concrete search            15 (3%)       7 (5%)       6 (5%)
Total                                   475          137          123
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Refined directly                  158 (84%)    446 (96%)    460 (96%)
Refined, some actions off          26 (14%)      14 (3%)      15 (3%)
Solved above the abstract plan       3 (2%)       6 (1%)       6 (1%)
Total                                   187          466          481
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
None                               57 (31%)    135 (29%)    137 (29%)
1 to 4                             72 (39%)    218 (47%)    228 (48%)
5 to 9                             25 (14%)      35 (8%)      36 (8%)
10 to 19                            10 (5%)     44 (10%)      43 (9%)
20 or more                         20 (11%)      28 (6%)      31 (7%)
Total                                   184          460          475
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
elevators-sat11-strips (14)          0         0         1        14        14         0         0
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
openstacks-sat11-strips (15)         0         0         4        15        15         4        14
openstacks-sat14-strips (12)         0         0         0        12        12         0         8
parcprinter-08-strips (10)           3         3        10        10        10        10         2
parcprinter-sat11-strips (4)         0         0         4         4         4         4         0
pipesworld-notankage (36)           17        17        21        29        30        22        12
pipesworld-tankage (47)             10        14        40        40        40        40        15
quantum-layout-sat23-strips (7)         3         2         7         7         7         7         0
satellite (34)                       8         5        29        34        34        29         6
sokoban-sat08-strips (30)            4         4        29        29        29        29        13
sokoban-sat11-strips (20)            1         1        19        19        19        19         4
tpp (29)                             5         7        14        29        29        14        11
transport-sat08-strips (2)           1         1         1         2         2         1         1
transport-sat11-strips (2)           0         0         0         2         2         0         0
woodworking-sat08-strips (11)         0         0        10        11        11        10         3
woodworking-sat11-strips (11)         0         0        11        11        11        11         0
zenotravel (13)                      4         4        13        13        13        13         8
Total (677)                        173       187       466       610       624       481       271
```
