# What ran where

`results.csv` records no commit, so each row below goes back to the PR whose merge last changed its status or runtime. State of main at #257 on 2026-12-02. #257 grows each scaled mode from the problems it proves, not from those every mode of its track proves.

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
| sat | LAMAᵅ | ✅ **current** | 2772 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 2772 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 677 | | #229 | broadwell | |
| | LAMA | ✅ **current** | 677 | | #229 | broadwell | |
| | LAMA with symmetry pruning | ✅ **current** | 677 | | #227 | broadwell | |
| | LAMA with symmetry pruningᵅ | ✅ **current** | 2772 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 677 | | #226 | broadwell | |
| opt | LMcutᵅ | ✅ **current** | 2638 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 2638 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 661 | | #229 | broadwell | |
| | LMcut | ✅ **current** | 661 | | #229 | broadwell | |
| | LMcut with symmetry pruning | ✅ **current** | 661 | | #225 | broadwell | |
| | LMcut with symmetry pruningᵅ | ✅ **current** | 2638 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 661 | | #226 | broadwell | |

## IPC resources

| Track | Mode | Status | Jobs | Classes (all / best) | Code | Partition | Lacks |
|---|---|---|---|---|---|---|---|
| sat | LAMAᵅ | ✅ **current** | 545 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 545 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 331 | | #229 | broadwell | |
| | LAMA | ✅ **current** | 331 | | #229 | broadwell | |
| | LAMA with symmetry pruning | ✅ **current** | 331 | | #227 | broadwell | |
| | LAMA with symmetry pruningᵅ | ✅ **current** | 545 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 331 | | #226 | broadwell | |
| opt | LMcutᵅ | ✅ **current** | 608 | all | #229 | broadwell | |
| | ASPᵅ | ✅ **current** | 608 | all | #229 | broadwell | |
| | ASP | ✅ **current** | 383 | | #229 | broadwell | |
| | LMcut | ✅ **current** | 383 | | #229 | broadwell | |
| | LMcut with symmetry pruning | ✅ **current** | 383 | | #225 | broadwell | |
| | LMcut with symmetry pruningᵅ | ✅ **current** | 608 | all | #252 | broadwell | |
| | rnd-g | ✅ **current** | 383 | | #226 | broadwell | |

## IPC unsolvability

| Track | Mode | Status | Jobs | Classes (all / best) | Code | Partition | Lacks |
|---|---|---|---|---|---|---|---|
| unsat | M&Sᵅ | ✅ **current** | 382 | all | #253 | broadwell | |
| | M&S | ✅ **current** | 110 | | #253 | broadwell | |
| | Blindᵅ | ✅ **current** | 382 | all | #256 | broadwell | |
| | Blind | ✅ **current** | 110 | | #256 | broadwell | |
| | Blind+ | ✅ **current** | 110 | | #256 | broadwell | |
| scaled | M&Sᵅ | ✅ **current** | 374 | largest | #253, #257 | broadwell | |
| | M&S | ✅ **current** | 445 | | #253, #257 | broadwell | |
| scaled-blind | Blindᵅ | ✅ **current** | 157 | largest | #256, #257 | broadwell | |
| | Blind | ✅ **current** | 297 | | #256, #257 | broadwell | |
| | Blind+ | ✅ **current** | 369 | | #256, #257 | broadwell | |
