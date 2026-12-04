# Benchmark report

2026-12-04 11:02 — experiments/ipc/opt/resources/results.csv

332 problems compared over asp, abs-asp, abs-lmcut, lmcut, lmcut-symmetry-pruning, abs-lmcut-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                     113 (34.0%)  110 (33.1%)  115 (34.6%)  167 (50.3%)  147 (44.3%)  117 (35.2%)  130 (39.2%)
Timeouts                        219 (66.0%)  222 (66.9%)  214 (64.5%)  163 (49.1%)  183 (55.1%)  212 (63.9%)  104 (31.3%)
Out of memory                      0 (0.0%)     0 (0.0%)     3 (0.9%)     0 (0.0%)     0 (0.0%)     3 (0.9%)   97 (29.2%)
Others                             0 (0.0%)     0 (0.0%)     0 (0.0%)     2 (0.6%)     2 (0.6%)     0 (0.0%)     1 (0.3%)
Total problems                          332          332          332          332          332          332          332
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut       LMcut+      LMcut+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                     107          107          108          108          108          108
Faster                           86 (80.4%)   21 (19.6%)   16 (14.8%)   92 (85.2%)   88 (81.5%)   20 (18.5%)
Found when the other did not              6            3            7           59           39            9
Median runtime                       5.71 s      10.05 s       7.05 s       2.58 s       3.03 s       7.15 s
Total runtime                    7,644.08 s   8,392.30 s   8,797.29 s   4,286.19 s   5,781.03 s   9,144.23 s
Shorter plan                       0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Same plan length               107 (100.0%) 107 (100.0%) 108 (100.0%) 108 (100.0%) 108 (100.0%) 108 (100.0%)
Median plan length                        9            9            9            9            9            9
Total plan length                     1,073        1,073        1,199        1,199        1,216        1,216
```

## Where the timeouts died

```
Killed during                          ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Abstract search                   116 (52%)     30 (14%)     34 (16%)
Guided concrete search              12 (5%)     36 (17%)     35 (17%)
Unguided concrete search           94 (42%)    148 (69%)    143 (67%)
Total                                   222          214          212
```

## How the successes were solved

```
Solved by                              ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
Refined directly                   62 (56%)     62 (54%)     61 (52%)
Refined, some actions off          14 (13%)     19 (17%)     23 (20%)
Solved above the abstract plan     34 (31%)     34 (30%)     33 (28%)
Total                                   110          115          117
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ       LMcutᵅ      LMcut+ᵅ
---------------------------------------------------------------------
None                                 0 (0%)       0 (0%)       0 (0%)
1 to 4                             42 (55%)     48 (59%)     50 (60%)
5 to 9                             34 (45%)     32 (40%)     31 (37%)
10 to 19                             0 (0%)       0 (0%)       0 (0%)
20 or more                           0 (0%)       1 (1%)       3 (4%)
Total                                    76           81           84
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ    LMcutᵅ     LMcut    LMcut+   LMcut+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
data-network-opt18-strips (20)        16        15        15        20        20        15        14
elevators-opt08-strips (30)         11         8        10        25        20        11        13
freecell (73)                       10        10         9        26        15         9        15
mprime (29)                         29        29        24        23        22        23        18
mystery (26)                        17        17        17        16        16        17        15
nomystery-opt11-strips (20)         10         8         9        18        15        11        16
openstacks-opt08-strips (30)         2         2         2         9        10         2         8
openstacks-opt14-strips (20)         0         0         0         0         0         0         0
tpp (24)                             5         5         5         7         8         5         6
transport-opt08-strips (30)          9        10        15        13        12        15        14
transport-opt11-strips (10)          0         0         1         1         1         1         2
transport-opt14-strips (19)          3         5         7         8         7         7         8
visitall-opt11-strips (1)            1         1         1         1         1         1         1
Total (332)                        113       110       115       167       147       117       130
```
