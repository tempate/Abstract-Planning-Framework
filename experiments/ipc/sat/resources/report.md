# Benchmark report

2026-12-04 11:02 — experiments/ipc/sat/resources/results.csv

304 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, abs-lama-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                      89 (29.3%)   92 (30.3%)  117 (38.5%)  278 (91.4%)  279 (91.8%)  116 (38.2%)  139 (45.7%)
Timeouts                        215 (70.7%)  201 (66.1%)  159 (52.3%)    24 (7.9%)    22 (7.2%)  160 (52.6%)  100 (32.9%)
Out of memory                      0 (0.0%)    10 (3.3%)    27 (8.9%)     0 (0.0%)     0 (0.0%)    27 (8.9%)   64 (21.1%)
Others                             0 (0.0%)     1 (0.3%)     1 (0.3%)     2 (0.7%)     3 (1.0%)     1 (0.3%)     1 (0.3%)
Total problems                          304          304          304          304          304          304          304
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                      85           85          117          117          116          116
Faster                           56 (65.9%)   29 (34.1%)     1 (0.9%)  116 (99.1%)  113 (97.4%)     3 (2.6%)
Found when the other did not              4            7            0          161          163            0
Median runtime                       8.03 s      10.35 s       9.92 s       2.28 s       2.61 s       9.61 s
Total runtime                    5,636.18 s   3,532.91 s   7,310.80 s     535.52 s     336.61 s   6,256.52 s
Shorter plan                     34 (40.0%)   10 (11.8%)   13 (11.1%)   70 (59.8%)   68 (58.6%)   13 (11.2%)
Same plan length                 41 (48.2%)   41 (48.2%)   34 (29.1%)   34 (29.1%)   35 (30.2%)   35 (30.2%)
Median plan length                        8           13           18           16         15.5           17
Total plan length                     1,238        1,546        4,911        4,075        4,055        4,875
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Abstraction                          1 (0%)       1 (1%)       1 (1%)
Abstract search                   109 (54%)       3 (2%)       3 (2%)
Guided concrete search              18 (9%)     49 (31%)     49 (31%)
Unguided concrete search           73 (36%)    106 (67%)    107 (67%)
Total                                   201          159          160
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Refined directly                   61 (66%)     89 (76%)     89 (77%)
Refined, some actions off          24 (26%)     20 (17%)     19 (16%)
Solved above the abstract plan       7 (8%)       8 (7%)       8 (7%)
Total                                    92          117          116
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
None                                 0 (0%)       0 (0%)       0 (0%)
1 to 4                             28 (33%)     35 (32%)     34 (31%)
5 to 9                             36 (42%)     37 (34%)     37 (34%)
10 to 19                             7 (8%)     12 (11%)     12 (11%)
20 or more                         14 (16%)     25 (23%)     25 (23%)
Total                                    85          109          108
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ     LAMAᵅ      LAMA     LAMA+    LAMA+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
data-network-sat18-strips (15)         0         1         1        12        12         1         0
elevators-sat08-strips (30)          2         6         8        30        30         8        11
elevators-sat11-strips (4)           0         0         0         4         4         0         0
freecell (73)                       16        13        10        72        72        10        35
mprime (29)                         28        28        29        29        29        29        19
mystery (26)                        17        17        17        17        17        17        13
nomystery-sat11-strips (20)          4         4         4        12        13         3         8
openstacks-sat08-strips (27)         5         6        24        27        27        24        27
thoughtful-sat14-strips (20)         5         5         5        15        15         5         5
tpp (24)                             6         6         6        24        24         6        12
transport-sat08-strips (30)          6         6        13        30        30        13         9
transport-sat11-strips (3)           0         0         0         3         3         0         0
transport-sat14-strips (3)           0         0         0         3         3         0         0
Total (304)                         89        92       117       278       279       116       139
```
