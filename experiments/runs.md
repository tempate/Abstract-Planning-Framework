# What ran where

`results.csv` records no commit, so each row below goes back to the PR whose merge last changed its status or runtime. State of main at #261 on 2026-12-04, which drops the IPC problems that copy an earlier one. #257 grows each scaled mode from the problems it proves, not from those every mode of its track proves.

On the 177 HTG problems Fast Downward cannot ground, the ASP, LAMA with symmetry pruning and LMcut with symmetry pruning rows are copies of LAMA's and LMcut's, not runs. Fast Downward has not moved since #12, so its rows hold on any commit. Broadwell is the default partition since 2026-11-25, so every row that ran on sunnycove is stale.

| Status | Meaning |
|---|---|
| ✅ **current** | latest relevant code, every class, on broadwell |
| ⚠️ **partly stale** | latest relevant code, but only the best class or partly on sunnycove |
| ❌ **stale** | lacks a result-changing PR on some rows, or ran on sunnycove |

| Classes | Meaning |
|---|---|
| all | every class `classes.txt` lists |
| best | one class per problem, the best of an earlier run |
| largest | one class per problem, its largest |

## HTG

| Track | Mode | Status | Jobs | Classes (all / best) | Code | Partition | Lacks |
|---|---|---|---|---|---|---|---|
| sat | LAMAᵅ | ✅ **current** | 3406 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 3406 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 266 | | #229 | broadwell | |
| | LAMA | ✅ **current** | 443 | | #229 | broadwell | |
| | LAMA with symmetry pruning | ✅ **current** | 443 | | #227 | broadwell | |
| | LAMA with symmetry pruningᵅ | ✅ **current** | 3406 | all | #252 | broadwell | |
| | Powerliftedᵅ | ✅ **current** | 3406 | all | #223 | broadwell | |
| | Powerlifted | ✅ **current** | 443 | | #223 | broadwell | |
| | rnd-g | ✅ **current** | 443 | | #226 | broadwell | |
| opt | LMcutᵅ | ✅ **current** | 3406 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 3406 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 266 | | #229 | broadwell | |
| | LMcut | ✅ **current** | 443 | | #229 | broadwell | |
| | LMcut with symmetry pruning | ✅ **current** | 443 | | #225 | broadwell | |
| | LMcut with symmetry pruningᵅ | ✅ **current** | 3406 | all | #252 | broadwell | |
| | Powerliftedᵅ | ✅ **current** | 3406 | all | #223 | broadwell | |
| | Powerlifted | ✅ **current** | 443 | | #223 | broadwell | |
| | rnd-g | ✅ **current** | 443 | | #226 | broadwell | |

## IPC symmetries

| Track | Mode | Status | Jobs | Classes (all / best) | Code | Partition | Lacks |
|---|---|---|---|---|---|---|---|
| sat | LAMAᵅ | ✅ **current** | 2667 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 2667 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 637 | | #229 | broadwell | |
| | LAMA | ✅ **current** | 637 | | #229 | broadwell | |
| | LAMA with symmetry pruning | ✅ **current** | 637 | | #227 | broadwell | |
| | LAMA with symmetry pruningᵅ | ✅ **current** | 2667 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 637 | | #226 | broadwell | |
| opt | LMcutᵅ | ✅ **current** | 2509 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 2509 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 602 | | #229 | broadwell | |
| | LMcut | ✅ **current** | 602 | | #229 | broadwell | |
| | LMcut with symmetry pruning | ✅ **current** | 602 | | #225 | broadwell | |
| | LMcut with symmetry pruningᵅ | ✅ **current** | 2509 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 602 | | #226 | broadwell | |

## IPC resources

| Track | Mode | Status | Jobs | Classes (all / best) | Code | Partition | Lacks |
|---|---|---|---|---|---|---|---|
| sat | LAMAᵅ | ✅ **current** | 508 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 508 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 304 | | #229 | broadwell | |
| | LAMA | ✅ **current** | 304 | | #229 | broadwell | |
| | LAMA with symmetry pruning | ✅ **current** | 304 | | #227 | broadwell | |
| | LAMA with symmetry pruningᵅ | ✅ **current** | 508 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 304 | | #226 | broadwell | |
| opt | LMcutᵅ | ✅ **current** | 537 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 537 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 332 | | #229 | broadwell | |
| | LMcut | ✅ **current** | 332 | | #229 | broadwell | |
| | LMcut with symmetry pruning | ✅ **current** | 332 | | #225 | broadwell | |
| | LMcut with symmetry pruningᵅ | ✅ **current** | 537 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 332 | | #226 | broadwell | |

## IPC unsolvability

| Track | Mode | Status | Jobs | Classes (all / best) | Code | Partition | Lacks |
|---|---|---|---|---|---|---|---|
| unsat | M&Sᵅ | ✅ **current** | 372 | all | #253 | broadwell | |
| | M&S | ✅ **current** | 107 | | #253 | broadwell | |
| | Blindᵅ | ✅ **current** | 372 | all | #256 | broadwell | |
| | Blind | ✅ **current** | 107 | | #256 | broadwell | |
| | Blind+ | ✅ **current** | 107 | | #256 | broadwell | |
| scaled | M&Sᵅ | ✅ **current** | 354 | largest | #253, #257 | broadwell | |
| | M&S | ✅ **current** | 425 | | #253, #257 | broadwell | |
| scaled-blind | Blindᵅ | ✅ **current** | 147 | largest | #256, #257 | broadwell | |
| | Blind | ✅ **current** | 287 | | #256, #257 | broadwell | |
| | Blind+ | ✅ **current** | 359 | | #256, #257 | broadwell | |
