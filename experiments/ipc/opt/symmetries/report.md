# Benchmark report

2026-12-04 11:02 — experiments/ipc/opt/symmetries/results.csv

602 problems compared over asp, abs-asp, abs-lmcut, lmcut, lmcut-symmetry-pruning, abs-lmcut-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     165 (27.4%)  166 (27.6%)  209 (34.7%)  255 (42.4%)  295 (49.0%)  225 (37.4%)  190 (31.6%)
Timeouts                        435 (72.3%)  435 (72.3%)  391 (65.0%)  345 (57.3%)  304 (50.5%)  375 (62.3%)  257 (42.7%)
Out of memory                      1 (0.2%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     1 (0.2%)     0 (0.0%)  146 (24.3%)
Others                             1 (0.2%)     1 (0.2%)     2 (0.3%)     2 (0.3%)     2 (0.3%)     2 (0.3%)     9 (1.5%)
Total problems                          602          602          602          602          602          602          602
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     159          159          204          204          220          220
Faster                          129 (81.1%)   30 (18.9%)   21 (10.3%)  183 (89.7%)  196 (89.1%)   24 (10.9%)
Found when the other did not              6            7            5           51           75            5
Median runtime                       4.79 s       6.47 s       5.12 s       2.68 s       2.97 s       5.57 s
Total runtime                   14,760.88 s  14,518.25 s  17,856.72 s  14,008.09 s  13,620.52 s  17,590.31 s
Shorter plan                       0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Same plan length               159 (100.0%) 159 (100.0%) 204 (100.0%) 204 (100.0%) 220 (100.0%) 220 (100.0%)
Median plan length                       11           11           15           15           17           17
Total plan length                     2,456        2,456        6,940        6,940        8,013        8,013
```

## Where the timeouts died

```
Killed during                          ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Abstract search                   385 (89%)    284 (73%)    283 (75%)
Guided concrete search              18 (4%)     85 (22%)     70 (19%)
Unguided concrete search            32 (7%)      22 (6%)      22 (6%)
Total                                   435          391          375
```

## How the successes were solved

```
Solved by                              ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Refined directly                   88 (53%)    128 (61%)    137 (61%)
Refined, some actions off          38 (23%)     42 (20%)     49 (22%)
Solved above the abstract plan     40 (24%)     39 (19%)     39 (17%)
Total                                   166          209          225
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
None                               49 (39%)     92 (54%)     98 (53%)
1 to 4                             38 (30%)     43 (25%)     51 (27%)
5 to 9                             19 (15%)      15 (9%)      14 (8%)
10 to 19                             8 (6%)       8 (5%)      10 (5%)
20 or more                         12 (10%)      12 (7%)      13 (7%)
Total                                   126          170          186
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ    LMcutᵅ     LMcut    LMcut+   LMcut+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
agricola-opt18-strips (20)           7        10         0         0         0         0         0
airport (50)                        11        11        27        27        28        28        17
barman-opt11-strips (20)             0         0         0         4         8         0         4
barman-opt14-strips (14)             0         0         0         0         3         0         0
childsnack-opt14-strips (20)         0         0         0         0         6         6         0
depot (9)                            1         1         3         2         3         2         1
driverlog (14)                       8         7         8        11        11         8        11
elevators-opt08-strips (4)           0         0         0         2         2         0         1
gripper (20)                         3         3         3         7        20         3         7
hiking-opt14-strips (20)            11        14        12         9        13        16        10
logistics00 (19)                     8         8        12        15        15        12         8
logistics98 (31)                     1         0         2         4         4         2         0
miconic (11)                         1         1         1        11        11         1         5
movie (30)                          30        30        30        30        30        30        30
mprime (21)                         20        20        16        16        15        15        11
mystery (17)                        10        10         9         8         8         8         7
nomystery-opt11-strips (10)          4         2         2         8         5         2         6
openstacks-opt08-strips (28)         0         0         0         7         8         0         6
openstacks-opt14-strips (14)         0         0         0         0         0         0         0
parcprinter-08-strips (10)           2         2         7         7         7         8         3
pipesworld-notankage (36)           11        10        12        14        15        12        12
pipesworld-tankage (47)              8         9         9         9        13        13        10
quantum-layout-opt23-strips (7)         4         4         4         4         4         4         0
satellite (34)                       5         5         7        10        11         7         5
sokoban-opt08-strips (30)            4         4        24        24        28        28        18
tpp (29)                             4         4         4         6         7         4         5
transport-opt08-strips (4)           3         3         3         3         3         3         3
transport-opt14-strips (4)           1         1         1         2         2         1         2
visitall-opt11-strips (1)            1         1         1         1         1         1         1
woodworking-opt08-strips (15)         3         3         8         8         7         7         3
zenotravel (13)                      4         3         4         6         7         4         4
Total (602)                        165       166       209       255       295       225       190
```
