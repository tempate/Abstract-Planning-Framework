# Benchmark report

2026-11-30 09:56 — experiments/ipc/sat/resources/results.csv

330 problems compared over asp, abs-asp, abs-lama, lama, lama-symmetry-pruning, abs-lama-symmetry-pruning, rnd-g; 1 dropped as unfinished

## Coverage

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ        rnd-g
-------------------------------------------------------------------------------------------------------------------------
Plans found                      88 (26.7%)   92 (27.9%)  122 (37.0%)  305 (92.4%)  305 (92.4%)  120 (36.4%)  146 (44.2%)
Timeouts                        242 (73.3%)  238 (72.1%)  181 (54.8%)    22 (6.7%)    22 (6.7%)  175 (53.0%)  110 (33.3%)
Out of memory                      0 (0.0%)     0 (0.0%)    27 (8.2%)     1 (0.3%)     0 (0.0%)   35 (10.6%)   73 (22.1%)
Others                             0 (0.0%)     0 (0.0%)     0 (0.0%)     2 (0.6%)     3 (0.9%)     0 (0.0%)     1 (0.3%)
Total problems                          330          330          330          330          330          330          330
```

## Head to head, over the problems both solved

```
Metric                                  ASP         ASPᵅ        LAMAᵅ         LAMA        LAMA+       LAMA+ᵅ
------------------------------------------------------------------------------------------------------------
Plans found by both                      85           85          122          122          120          120
Faster                           53 (62.4%)   32 (37.6%)     3 (2.5%)  119 (97.5%)  117 (97.5%)     3 (2.5%)
Found when the other did not              3            7            0          183          185            0
Median runtime                       8.47 s      10.04 s      10.49 s       2.68 s       2.64 s      10.43 s
Total runtime                    6,559.83 s   3,546.61 s   7,008.55 s     533.77 s     350.53 s   6,740.09 s
Shorter plan                     31 (36.5%)   12 (14.1%)   17 (13.9%)   68 (55.7%)   72 (60.0%)   13 (10.8%)
Same plan length                 42 (49.4%)   42 (49.4%)   37 (30.3%)   37 (30.3%)   35 (29.2%)   35 (29.2%)
Median plan length                        8           11           20           18         17.5           20
Total plan length                     1,238        1,490        5,719        4,910        4,856        5,755
```

## Where the timeouts died

```
Killed during                          ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Abstraction                          4 (2%)       4 (2%)       1 (1%)
Abstract search                   135 (57%)       3 (2%)       3 (2%)
Guided concrete search             28 (12%)     63 (35%)     60 (34%)
Unguided concrete search           71 (30%)    111 (61%)    111 (63%)
Total                                   238          181          175
```

## How the successes were solved

```
Solved by                              ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
Refined directly                   61 (66%)     94 (77%)     93 (78%)
Refined, some actions off          24 (26%)     20 (16%)     19 (16%)
Solved above the abstract plan       7 (8%)       8 (7%)       8 (7%)
Total                                    92          122          120
```

## Deletes relaxed by the refined plans

```
Deletes relaxed                        ASPᵅ        LAMAᵅ       LAMA+ᵅ
---------------------------------------------------------------------
None                                 0 (0%)       0 (0%)       0 (0%)
1 to 4                             28 (33%)     36 (32%)     34 (30%)
5 to 9                             36 (42%)     38 (33%)     37 (33%)
10 to 19                             7 (8%)     12 (11%)     12 (11%)
20 or more                         14 (16%)     28 (25%)     29 (26%)
Total                                    85          114          112
```

## Plans found by domain

```
Domain (problems)                  ASP      ASPᵅ     LAMAᵅ      LAMA     LAMA+    LAMA+ᵅ     rnd-g
--------------------------------------------------------------------------------------------------
data-network-sat18-strips (15)         0         1         1        12        12         1         0
elevators-sat08-strips (30)          2         6         7        30        30         8        11
elevators-sat11-strips (14)          0         0         0        14        14         0         0
freecell (73)                       15        13        10        72        72        10        35
mprime (29)                         28        28        29        29        29        29        19
mystery (26)                        17        17        17        17        17        17        13
nomystery-sat11-strips (19)          4         4         6        12        12         3         8
openstacks-sat08-strips (27)         5         6        24        27        27        24        27
openstacks-sat11-strips (7)          0         0         4         7         7         4         7
thoughtful-sat14-strips (20)         5         5         5        15        15         5         5
tpp (24)                             6         6         6        24        24         6        12
transport-sat08-strips (30)          6         6        13        30        30        13         9
transport-sat11-strips (13)          0         0         0        13        13         0         0
transport-sat14-strips (3)           0         0         0         3         3         0         0
Total (330)                         88        92       122       305       305       120       146
```
