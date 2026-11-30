# Benchmark report

2026-11-30 15:51 — experiments/htg/opt/results.csv

329 problems compared over asp, abs-asp, abs-lmcut, lmcut, abs-powerlifted, powerlifted, lmcut-symmetry-pruning, abs-lmcut-symmetry-pruning, rnd-g; 114 dropped as unfinished

## Coverage

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut Powerliftedᵅ  Powerlifted       LMcut+      LMcut+ᵅ        rnd-g
---------------------------------------------------------------------------------------------------------------------------------------------------
Plans found                      62 (18.8%)   80 (24.3%)  116 (35.3%)   58 (17.6%)   86 (26.1%)   35 (10.6%)  121 (36.8%)  175 (53.2%)   66 (20.1%)
Timeouts                        121 (36.8%)  139 (42.2%)  193 (58.7%)  199 (60.5%)  237 (72.0%)  292 (88.8%)  136 (41.3%)  116 (35.3%)  109 (33.1%)
Out of memory                   146 (44.4%)  110 (33.4%)    20 (6.1%)   72 (21.9%)     6 (1.8%)     2 (0.6%)   72 (21.9%)   38 (11.6%)  154 (46.8%)
Others                             0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Total problems                          329          329          329          329          329          329          329          329          329
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ       LMcutᵅ        LMcut Powerliftedᵅ  Powerlifted       LMcut+      LMcut+ᵅ
--------------------------------------------------------------------------------------------------------------------------------------
Plans found by both                      57           57           55           55           30           30          118          118
Faster                           31 (54.4%)   26 (45.6%)   39 (70.9%)   16 (29.1%)    9 (30.0%)   21 (70.0%)   37 (31.4%)   81 (68.6%)
Found when the other did not              5           23           61            3           56            5            3           57
Median runtime                      47.70 s      34.62 s      10.52 s      43.88 s      12.78 s       2.64 s      24.30 s       6.52 s
Total runtime                    7,160.03 s   6,962.41 s   3,530.87 s  17,320.39 s   1,916.09 s   2,959.05 s  24,353.80 s   7,494.74 s
Shorter plan                       0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Same plan length                57 (100.0%)  57 (100.0%)  55 (100.0%)  55 (100.0%)  30 (100.0%)  30 (100.0%) 118 (100.0%) 118 (100.0%)
Median plan length                        8            8            8            8            2            2           12           12
Total plan length                       451          451          397          397          137          137        1,518        1,518
```

## Where the timeouts died

```
Killed during                          ASPᵅ       LMcutᵅ Powerliftedᵅ      LMcut+ᵅ
----------------------------------------------------------------------------------
Abstract search                    83 (60%)    136 (70%)   236 (100%)     97 (84%)
Translating the task to ASP          0 (0%)       0 (0%)       0 (0%)       1 (1%)
Guided concrete search               0 (0%)     38 (20%)       0 (0%)     18 (16%)
Unguided concrete search             0 (0%)     19 (10%)       1 (0%)       0 (0%)
Extended concrete search           56 (40%)       0 (0%)       0 (0%)       0 (0%)
Total                                   139          193          237          116
```

## How the successes were solved

```
Solved by                              ASPᵅ       LMcutᵅ Powerliftedᵅ      LMcut+ᵅ
----------------------------------------------------------------------------------
Refined directly                   70 (88%)    106 (91%)     80 (93%)    173 (99%)
Refined, some actions off            0 (0%)       0 (0%)       2 (2%)       0 (0%)
Solved above the abstract plan     10 (12%)      10 (9%)       4 (5%)       2 (1%)
Total                                    80          116           86          175
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ       LMcutᵅ Powerliftedᵅ      LMcut+ᵅ
----------------------------------------------------------------------------------
None                                 1 (1%)       1 (1%)       2 (2%)       2 (1%)
1 to 4                             28 (40%)     42 (40%)     18 (22%)     83 (48%)
5 to 9                               0 (0%)       0 (0%)       0 (0%)       0 (0%)
10 to 19                           26 (37%)     47 (44%)     46 (56%)     66 (38%)
20 or more                         15 (21%)     16 (15%)     16 (20%)     22 (13%)
Total                                    70          106           82          173
```

## Plans found by domain

```
Domain (problems)                 Size       ASP      ASPᵅ    LMcutᵅ     LMcutPowerliftedᵅPowerlifted    LMcut+   LMcut+ᵅ     rnd-g
-----------------------------------------------------------------------------------------------------------------------------------
blocksworld-large-simple (40)    goal-2         3         5        10         3        10         0         3        10         9
                                goal-3         3         5        10         3        10         0         3        10         1
                                goal-4         3         5        10         3        10         0         3        10         1
                                goal-5         2         5        10         3        10         0         3        10         0
childsnack-contents (44)    parsize1-cham3        12        12        12         5         8         2        12        12         2
                            parsize1-cham5         0         0         7         0         0         0        12        12         0
                            parsize1-cham7         0         0         0         0         0         0         7         7         0
                            parsize2-cham3         6         5         5         2         2         0        12        12         2
                            parsize2-cham5         0         0         0         0         0         0         7         7         0
                            parsize2-cham7         0         0         0         0         0         0         2         6         0
                            parsize3-cham3         3         2         2         1         0         0        10        11         0
                            parsize3-cham5         0         0         0         0         0         0         5         7         0
                            parsize3-cham7         0         0         0         0         0         0         0         2         0
                            parsize4-cham3         0         0         0         0         0         0         7         7         0
                            parsize4-cham5         0         0         0         0         0         0         0         2         0
                            parsize4-cham7         0         0         0         0         0         0         0         0         0
gnad-et-al-aaai19-large-instances (86)agricola-large         0         0         0         0         0         0         0         0         0
                            depots-large         0         0         0         0         0         0         0         0         0
                            satellite-large         0         0         0         0         0         0         0         0         0
                             tpp-large         0         0         0         0         0         0         0         0         0
logistics-large-simple (24)     goal-1         2         5         6         5         6         5         1         6         6
                                goal-2         1         4         6         3         5         0         1         5         6
                                goal-3         0         4         6         2         0         0         1         5         3
                                goal-4         0         4         6         1         0         0         1         5         3
organic-synthesis-MIT (2)                      2         0         0         2         1         2         2         0         2
organic-synthesis-alkene (18)                  15        15        16        15        15        18        15        16        18
organic-synthesis-original (3)                   0         0         0         1         0         1         1         0         0
pipesworld-tankage-nosplit (17)                   6         6         7         6         8         6        10        10        11
rovers-large-simple (10)        goal-2         1         1         1         1         1         1         1         1         1
                                goal-4         3         2         2         2         0         0         2         2         1
                                goal-6         0         0         0         0         0         0         0         0         0
                                goal-8         0         0         0         0         0         0         0         0         0
Total (329)                                   62        80       116        58        86        35       121       175        66
```
