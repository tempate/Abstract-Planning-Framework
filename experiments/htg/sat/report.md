# Benchmark report

2026-11-30 09:56 — experiments/htg/sat/results.csv

443 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, abs-lama-symmetry-pruning, abs-powerlifted, powerlifted, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ Powerliftedᵅ  Powerlifted        rnd-g
---------------------------------------------------------------------------------------------------------------------------------------------------
Plans found                      79 (17.8%)   99 (22.3%)  242 (54.6%)  219 (49.4%)  180 (40.6%)  238 (53.7%)  288 (65.0%)  325 (73.4%)  111 (25.1%)
Timeouts                         89 (20.1%)  106 (23.9%)    28 (6.3%)    38 (8.6%)   77 (17.4%)    38 (8.6%)    13 (2.9%)    41 (9.3%)  202 (45.6%)
Out of memory                   275 (62.1%)  238 (53.7%)  173 (39.1%)  186 (42.0%)  186 (42.0%)  167 (37.7%)  142 (32.1%)   77 (17.4%)  130 (29.3%)
Others                             0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)     0 (0.0%)
Total problems                          443          443          443          443          443          443          443          443          443
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ Powerliftedᵅ  Powerlifted
--------------------------------------------------------------------------------------------------------------------------------------
Plans found by both                      74           74          196          196          165          165          254          254
Faster                           38 (51.4%)   36 (48.6%)  141 (71.9%)   55 (28.1%)   67 (40.6%)   98 (59.4%)   95 (37.4%)  159 (62.6%)
Found when the other did not              5           25           46           23           15           73           34           71
Median runtime                      19.52 s      14.54 s       8.34 s      26.08 s      11.78 s       4.84 s      10.49 s       6.40 s
Total runtime                   10,776.49 s   6,379.93 s  15,193.16 s  21,577.15 s  22,052.26 s   7,551.05 s   8,398.39 s  14,105.43 s
Shorter plan                     15 (20.3%)   15 (20.3%)    13 (6.6%)   35 (17.9%)   36 (21.8%)    11 (6.7%)   39 (15.4%)   32 (12.6%)
Same plan length                 44 (59.5%)   44 (59.5%)  148 (75.5%)  148 (75.5%)  118 (71.5%)  118 (71.5%)  183 (72.0%)  183 (72.0%)
Median plan length                       15           14           21         20.5           18           18           21           21
Total plan length                       968          991        8,583        8,482        3,853        3,863        9,406        9,432
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ       LAMA+ᵅ Powerliftedᵅ
----------------------------------------------------------------------------------
Abstract search                  106 (100%)     20 (71%)     32 (84%)     10 (77%)
Guided concrete search               0 (0%)      5 (18%)       3 (8%)      2 (15%)
Translating the task                 0 (0%)       2 (7%)       3 (8%)       1 (8%)
Translating the task to ASP          0 (0%)       1 (4%)       0 (0%)       0 (0%)
Total                                   106           28           38           13
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ       LAMA+ᵅ Powerliftedᵅ
----------------------------------------------------------------------------------
Refined directly                  99 (100%)   242 (100%)   238 (100%)   287 (100%)
Refined, some actions off            0 (0%)       0 (0%)       0 (0%)       1 (0%)
Solved above the abstract plan       0 (0%)       0 (0%)       0 (0%)       0 (0%)
Total                                    99          242          238          288
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ       LAMA+ᵅ Powerliftedᵅ
----------------------------------------------------------------------------------
None                                 6 (6%)      11 (5%)      11 (5%)      19 (7%)
1 to 4                             40 (40%)    136 (56%)    136 (57%)    128 (44%)
5 to 9                               0 (0%)       5 (2%)       0 (0%)       6 (2%)
10 to 19                           32 (32%)     65 (27%)     69 (29%)    103 (36%)
20 or more                         21 (21%)     25 (10%)      22 (9%)     32 (11%)
Total                                    99          242          238          288
```

## Plans found by domain

```
Domain (problems)                 Size       ASP      ASPᵅ     LAMAᵅ      LAMA     LAMA+    LAMA+ᵅPowerliftedᵅPowerlifted     rnd-g
-----------------------------------------------------------------------------------------------------------------------------------
blocksworld-large-simple (40)    goal-2         3         5        10         3         3        10        10        10         2
                                goal-3         3         5        10         3         3        10        10         4         0
                                goal-4         3         5        10         3         3        10        10         3         0
                                goal-5         2         4        10         3         3        10        10         3         0
childsnack-contents (44)    parsize1-cham3        12        12        12        12        12        12        12        12        12
                            parsize1-cham5         0         0        12        12        12        12        12        12        11
                            parsize1-cham7         0         0        12        12        12        12        12        12         3
                            parsize2-cham3        12        12        12        12        12        12        12        12        10
                            parsize2-cham5         0         0        12        12        12        12        12        12         3
                            parsize2-cham7         0         0        12        12        12        12        12         7         1
                            parsize3-cham3         7         8        12        12        12        12        12        12         8
                            parsize3-cham5         0         0        11         9         9        12        11         8         1
                            parsize3-cham7         0         0         6         5         5         8         5         2         0
                            parsize4-cham3         3         7        11        11        10        12        12        12         6
                            parsize4-cham5         0         0         2         2         1         3         2         3         0
                            parsize4-cham7         0         0         0         0         0         0         0         0         0
gnad-et-al-aaai19-large-instances (97)agricola-large         0         0        21        18         0        14        25        25         0
                            depots-large         0         0         0         1         0         0         0         7         0
                            satellite-large         0         0         3         5         2         0         2         4         0
                             tpp-large         0         0         0         9         9         0         0         9         0
logistics-large-simple (24)     goal-1         2         5         6         5         1         6         6         6         4
                                goal-2         0         4         6         5         1         6         6         6         2
                                goal-3         0         1         6         5         1         6         6         6         1
                                goal-4         0         4         6         5         1         6         6         6         0
organic-synthesis-MIT (18)                     2         0         0         2         2         0         4        18        10
organic-synthesis-alkene (18)                  15        15        16        15        15        16        15        18        18
organic-synthesis-original (20)                   1         0         0         1         1         0         0        16         2
pipesworld-tankage-nosplit (47)                   6         6        14        15        16        15        46        45        11
rovers-large-simple (35)        goal-2         1         1         1         1         1         1         5         7         3
                                goal-4         3         2         3         3         3         3         7         9         2
                                goal-6         3         2         3         3         3         3         3         9         1
                                goal-8         1         1         3         3         3         3         3        10         0
Total (443)                                   79        99       242       219       180       238       288       325       111
```
