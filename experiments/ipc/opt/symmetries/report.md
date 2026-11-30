# Benchmark report

2026-11-30 09:56 — experiments/ipc/opt/symmetries/results.csv

518 problems compared over asp, abs-asp, abs-lmcut, lmcut, lmcut-symmetry-pruning, abs-lmcut-symmetry-pruning, rnd-g; 143 dropped as unfinished

## Coverage

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     125 (24.1%)  126 (24.3%)  135 (26.1%)  193 (37.3%)  224 (43.2%)  146 (28.2%)  140 (27.0%)
Timeouts                        392 (75.7%)  391 (75.5%)  382 (73.7%)  324 (62.5%)  292 (56.4%)  371 (71.6%)  221 (42.7%)
Out of memory                      1 (0.2%)     1 (0.2%)     0 (0.0%)     0 (0.0%)     1 (0.2%)     0 (0.0%)  149 (28.8%)
Others                             0 (0.0%)     0 (0.0%)     1 (0.2%)     1 (0.2%)     1 (0.2%)     1 (0.2%)     8 (1.5%)
Total problems                          518          518          518          518          518          518          518
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     120          120          129          129          142          142
Faster                           94 (78.3%)   26 (21.7%)   25 (19.4%)  104 (80.6%)  120 (84.5%)   22 (15.5%)
Found when the other did not              5            6            6           64           82            4
Median runtime                       9.59 s      11.02 s       7.76 s       3.33 s       2.98 s       6.73 s
Total runtime                   13,455.51 s  15,083.93 s  11,206.14 s   5,955.70 s   7,807.22 s  11,258.94 s
Shorter plan                       0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Same plan length               120 (100.0%) 120 (100.0%) 129 (100.0%) 129 (100.0%) 142 (100.0%) 142 (100.0%)
Median plan length                       12           12           14           14           16           16
Total plan length                     2,051        2,051        2,766        2,766        3,072        3,072
```

## Where the timeouts died

```
Killed during                          ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Abstract search                   343 (88%)    297 (78%)    272 (73%)
Guided concrete search              16 (4%)     74 (19%)     77 (21%)
Unguided concrete search            32 (8%)      11 (3%)      22 (6%)
Total                                   391          382          371
```

## How the successes were solved

```
Solved by                              ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Refined directly                   79 (63%)     89 (66%)     96 (66%)
Refined, some actions off            5 (4%)       6 (4%)      11 (8%)
Solved above the abstract plan     42 (33%)     40 (30%)     39 (27%)
Total                                   126          135          146
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
None                               13 (15%)     23 (24%)     25 (23%)
1 to 4                             32 (38%)     35 (37%)     45 (42%)
5 to 9                             20 (24%)     15 (16%)     14 (13%)
10 to 19                             6 (7%)       8 (8%)      10 (9%)
20 or more                         13 (15%)     14 (15%)     13 (12%)
Total                                    84           95          107
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ    LMcutᵅ     LMcut    LMcut+   LMcut+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
agricola-opt18-strips (20)           7        11         0         0         0         0         0
airport (19)                        11        11        19        19        19        19        16
barman-opt11-strips (20)             0         0         0         4         8         0         4
barman-opt14-strips (14)             0         0         0         0         3         0         0
childsnack-opt14-strips (20)         0         0         0         0         6         6         0
depot (9)                            1         1         4         3         3         2         1
driverlog (13)                       7         6         7        10        10         7        10
elevators-opt08-strips (4)           0         0         0         3         2         0         1
elevators-opt11-strips (2)           0         0         0         2         2         0         1
gripper (20)                         3         3         3         7        20         3         7
hiking-opt14-strips (20)            11        13        13         9        13        16        10
logistics00 (19)                     8         8        12        15        15        12         8
logistics98 (31)                     1         0         2         4         4         2         0
miconic (11)                         1         1         1        11        11         1         5
mprime (21)                         20        20        16        16        15        15        11
mystery (16)                        10        10         8         8         8         8         7
nomystery-opt11-strips (10)          4         2         2         8         5         2         6
openstacks-opt08-strips (28)         0         0         0         8         8         0         6
openstacks-opt11-strips (20)         0         0         0         5         5         0         3
openstacks-opt14-strips (14)         0         0         0         0         0         0         0
pipesworld-notankage (34)            9         9        10        13        13        10        10
pipesworld-tankage (47)              8         8        10         9        13        13        10
quantum-layout-opt23-strips (7)         4         4         4         4         4         4         0
satellite (34)                       5         5         7        10        11         7         5
sokoban-opt08-strips (3)             1         1         2         2         2         2         2
sokoban-opt11-strips (2)             1         1         2         2         2         2         2
tpp (29)                             4         4         4         6         7         4         5
transport-opt08-strips (4)           3         3         3         3         3         3         3
transport-opt14-strips (4)           1         1         1         2         2         1         2
visitall-opt11-strips (1)            1         1         1         1         1         1         1
woodworking-opt08-strips (5)         0         0         0         1         1         1         0
woodworking-opt11-strips (4)         0         0         0         1         1         1         0
zenotravel (13)                      4         3         4         7         7         4         4
Total (518)                        125       126       135       193       224       146       140
```
