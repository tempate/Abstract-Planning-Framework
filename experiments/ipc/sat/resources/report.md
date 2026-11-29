# Benchmark report

2026-11-29 13:14 — experiments/ipc/sat/resources/results.csv

331 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, rnd-g

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+        rnd-g
------------------------------------------------------------------------------------------------------------
Plans found                      89 (26.9%)   92 (27.8%)  121 (36.6%)  305 (92.1%)  306 (92.4%)  146 (44.1%)
Timeouts                        242 (73.1%)  228 (68.9%)  174 (52.6%)    24 (7.3%)    22 (6.6%)  111 (33.5%)
Out of memory                      0 (0.0%)    10 (3.0%)   35 (10.6%)     0 (0.0%)     0 (0.0%)   73 (22.1%)
Others                             0 (0.0%)     1 (0.3%)     1 (0.3%)     2 (0.6%)     3 (0.9%)     1 (0.3%)
Total problems                          331          331          331          331          331          331
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA
----------------------------------------------------------------------------------
Plans found by both                      85           85          121          121
Faster                           56 (65.9%)   29 (34.1%)     1 (0.8%)  120 (99.2%)
Found when the other did not              4            7            0          184
Median runtime                       8.03 s      10.35 s      10.20 s       2.29 s
Total runtime                    5,636.18 s   3,532.91 s   7,792.18 s     548.08 s
Shorter plan                     34 (40.0%)   10 (11.8%)   13 (10.7%)   74 (61.2%)
Same plan length                 41 (48.2%)   41 (48.2%)   34 (28.1%)   34 (28.1%)
Median plan length                        8           13           20           18
Total plan length                     1,238        1,546        5,791        4,876
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ
--------------------------------------------------------
Abstraction                          1 (0%)       1 (1%)
Abstract search                   136 (60%)       3 (2%)
Guided concrete search              18 (8%)     60 (34%)
Unguided concrete search           73 (32%)    110 (63%)
Total                                   228          174
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ
--------------------------------------------------------
Refined directly                   61 (66%)     93 (77%)
Refined, some actions off          24 (26%)     20 (17%)
Solved above the abstract plan       7 (8%)       8 (7%)
Total                                    92          121
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ
--------------------------------------------------------
None                                 0 (0%)       0 (0%)
1 to 4                             28 (33%)     35 (31%)
5 to 9                             36 (42%)     37 (33%)
10 to 19                             7 (8%)     12 (11%)
20 or more                         14 (16%)     29 (26%)
Total                                    85          113
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ     LAMAᵅ      LAMA     LAMA+     rnd-g
----------------------------------------------------------------------------------------
data-network-sat18-strips (15)         0         1         1        12        12         0
elevators-sat08-strips (30)          2         6         8        30        30        11
elevators-sat11-strips (14)          0         0         0        14        14         0
freecell (73)                       16        13        10        72        72        35
mprime (29)                         28        28        29        29        29        19
mystery (26)                        17        17        17        17        17        13
nomystery-sat11-strips (20)          4         4         4        12        13         8
openstacks-sat08-strips (27)         5         6        24        27        27        27
openstacks-sat11-strips (7)          0         0         4         7         7         7
thoughtful-sat14-strips (20)         5         5         5        15        15         5
tpp (24)                             6         6         6        24        24        12
transport-sat08-strips (30)          6         6        13        30        30         9
transport-sat11-strips (13)          0         0         0        13        13         0
transport-sat14-strips (3)           0         0         0         3         3         0
Total (331)                         89        92       121       305       306       146
```
