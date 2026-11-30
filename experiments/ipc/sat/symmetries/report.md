# Benchmark report

2026-11-30 09:56 — experiments/ipc/sat/symmetries/results.csv

557 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, abs-lama-symmetry-pruning, rnd-g; 120 dropped as unfinished

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     128 (23.0%)  145 (26.0%)  358 (64.3%)  507 (91.0%)  521 (93.5%)  378 (67.9%)  217 (39.0%)
Timeouts                        410 (73.6%)  396 (71.1%)  123 (22.1%)    35 (6.3%)    33 (5.9%)  107 (19.2%)  183 (32.9%)
Out of memory                     19 (3.4%)    16 (2.9%)   75 (13.5%)    14 (2.5%)     1 (0.2%)   71 (12.7%)  149 (26.8%)
Others                             0 (0.0%)     0 (0.0%)     1 (0.2%)     1 (0.2%)     2 (0.4%)     1 (0.2%)     8 (1.4%)
Total problems                          557          557          557          557          557          557          557
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     125          125          355          355          373          373
Faster                           87 (69.6%)   38 (30.4%)     9 (2.5%)  346 (97.5%)  340 (91.2%)    33 (8.8%)
Found when the other did not              3           20            3          152          148            5
Median runtime                       7.45 s       9.42 s      11.97 s       3.50 s       2.85 s       7.00 s
Total runtime                   13,493.23 s  14,023.54 s  21,135.87 s   6,387.69 s  15,636.93 s  20,865.21 s
Shorter plan                     53 (42.4%)   15 (12.0%)   68 (19.2%)  160 (45.1%)  124 (33.2%)   76 (20.4%)
Same plan length                 57 (45.6%)   57 (45.6%)  127 (35.8%)  127 (35.8%)  173 (46.4%)  173 (46.4%)
Median plan length                       16           19           56           49           52           56
Total plan length                     2,621        3,270       27,943       25,439       26,941       28,615
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Abstract search                   358 (90%)     13 (11%)     12 (11%)
Guided concrete search              23 (6%)    105 (85%)     89 (83%)
Unguided concrete search            15 (4%)       5 (4%)       6 (6%)
Total                                   396          123          107
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Refined directly                  118 (81%)    337 (94%)    357 (94%)
Refined, some actions off          26 (18%)      15 (4%)      15 (4%)
Solved above the abstract plan       1 (1%)       6 (2%)       6 (2%)
Total                                   145          358          378
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
None                               15 (10%)     37 (11%)     38 (10%)
1 to 4                             73 (51%)    201 (57%)    224 (60%)
5 to 9                             25 (17%)     39 (11%)     36 (10%)
10 to 19                            10 (7%)     43 (12%)     43 (12%)
20 or more                         21 (15%)      32 (9%)      31 (8%)
Total                                   144          352          372
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ     LAMAᵅ      LAMA     LAMA+    LAMA+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
agricola-sat18-strips (20)           0         0        10        12        11        13         5
airport (19)                        14        14        19        19        19        19        16
barman-sat11-strips (20)             0         0         0        20        20         0         0
barman-sat14-strips (20)             0         0         0        20        20         1         0
childsnack-sat14-strips (20)         0         1         8         6        19        20         0
depot (9)                            2         3         6         8         9         6         4
driverlog (13)                       7         8        13        13        13        13        10
elevators-sat08-strips (15)          0         0         8        15        15         8         5
elevators-sat11-strips (14)          0         0         0        14        14         0         0
gripper (20)                         4         5         5        20        20         5        20
hiking-sat14-strips (20)             2         7        15        20        20        16         2
logistics00 (19)                     9         9        19        19        19        19        15
logistics98 (31)                     4         6        28        31        31        27         2
miconic (11)                         2         3        11        11        11        11        11
mprime (21)                         21        21        21        21        21        21        10
mystery (16)                        10        10        10        10        10        10         5
nomystery-sat11-strips (14)          4         4        10         9         9        10         6
openstacks-sat08-strips (29)         4         5        23        29        29        23        29
openstacks-sat11-strips (15)         0         0         4        15        15         4        14
openstacks-sat14-strips (12)         0         0         0        12        12         0         8
pipesworld-notankage (34)           15        15        18        27        28        20        10
pipesworld-tankage (47)             10        14        39        40        40        40        15
quantum-layout-sat23-strips (7)         3         2         7         7         7         7         0
satellite (34)                       6         5        28        34        34        29         6
sokoban-sat08-strips (7)             1         1         6         6         6         6         2
sokoban-sat11-strips (5)             0         0         4         4         4         4         0
tpp (29)                             5         7        14        29        29        14        11
transport-sat08-strips (2)           1         1         1         2         2         1         1
transport-sat11-strips (2)           0         0         0         2         2         0         0
woodworking-sat08-strips (8)         0         0         7         8         8         7         2
woodworking-sat11-strips (11)         0         0        11        11        11        11         0
zenotravel (13)                      4         4        13        13        13        13         8
Total (557)                        128       145       358       507       521       378       217
```
