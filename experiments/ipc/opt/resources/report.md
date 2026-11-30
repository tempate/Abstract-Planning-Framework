# Benchmark report

2026-11-30 15:53 — experiments/ipc/opt/resources/results.csv

383 problems compared over asp, abs-asp, abs-lmcut, lmcut, lmcut-symmetry-pruning, abs-lmcut-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     125 (32.6%)  121 (31.6%)  130 (33.9%)  199 (52.0%)  176 (46.0%)  134 (35.0%)  153 (39.9%)
Timeouts                        258 (67.4%)  262 (68.4%)  250 (65.3%)  182 (47.5%)  205 (53.5%)  246 (64.2%)  119 (31.1%)
Out of memory                      0 (0.0%)     0 (0.0%)     3 (0.8%)     0 (0.0%)     0 (0.0%)     3 (0.8%)  110 (28.7%)
Others                             0 (0.0%)     0 (0.0%)     0 (0.0%)     2 (0.5%)     2 (0.5%)     0 (0.0%)     1 (0.3%)
Total problems                          383          383          383          383          383          383          383
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     117          117          122          122          123          123
Faster                           92 (78.6%)   25 (21.4%)   21 (17.2%)  101 (82.8%)   97 (78.9%)   26 (21.1%)
Found when the other did not              8            4            8           77           53           11
Median runtime                       7.13 s      11.51 s       7.05 s       2.73 s       3.36 s       7.45 s
Total runtime                    8,344.08 s   9,154.02 s  10,315.19 s   6,113.27 s   7,387.88 s  10,718.53 s
Shorter plan                       0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Same plan length               117 (100.0%) 117 (100.0%) 122 (100.0%) 122 (100.0%) 123 (100.0%) 123 (100.0%)
Median plan length                        9            9           11           11           11           11
Total plan length                     1,240        1,240        1,459        1,459        1,492        1,492
```

## Where the timeouts died

```
Killed during                          ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Abstract search                   147 (56%)     31 (12%)     35 (14%)
Guided concrete search              14 (5%)     43 (17%)     42 (17%)
Unguided concrete search          101 (39%)    176 (70%)    169 (69%)
Total                                   262          250          246
```

## How the successes were solved

```
Solved by                              ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Refined directly                   66 (55%)     69 (53%)     68 (51%)
Refined, some actions off          15 (12%)     21 (16%)     27 (20%)
Solved above the abstract plan     40 (33%)     40 (31%)     39 (29%)
Total                                   121          130          134
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
None                                 0 (0%)       0 (0%)       0 (0%)
1 to 4                             47 (58%)     56 (62%)     58 (61%)
5 to 9                             34 (42%)     32 (36%)     31 (33%)
10 to 19                             0 (0%)       0 (0%)       0 (0%)
20 or more                           0 (0%)       2 (2%)       6 (6%)
Total                                    81           90           95
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ    LMcutᵅ     LMcut    LMcut+   LMcut+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
data-network-opt18-strips (20)        16        15        15        20        20        15        14
elevators-opt08-strips (30)         11         8        10        25        20        11        13
elevators-opt11-strips (20)          8         6         7        20        17         9        11
freecell (73)                       10        10         9        26        15         9        15
mprime (29)                         29        29        24        23        22        23        18
mystery (26)                        17        17        17        16        16        17        15
nomystery-opt11-strips (20)         10         8         9        18        15        11        16
openstacks-opt08-strips (30)         2         2         2         9        10         2         8
openstacks-opt11-strips (20)         0         0         0         4         5         0         3
openstacks-opt14-strips (20)         0         0         0         0         0         0         0
tpp (24)                             5         5         5         7         8         5         6
transport-opt08-strips (30)          9        10        15        13        12        15        14
transport-opt11-strips (20)          4         5         9         9         8         9        11
transport-opt14-strips (20)          3         5         7         8         7         7         8
visitall-opt11-strips (1)            1         1         1         1         1         1         1
Total (383)                        125       121       130       199       176       134       153
```
