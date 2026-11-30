# What ran where

`results.csv` records no commit, so each row below goes back to the PR whose merge last changed its status or runtime. State of main at #252 on 2026-11-30.

Latest code means main at #221. The PRs after #181 that change a result are #185 (opt fallback), #203 (fixed PDDL Symmetries seed, so the classes change), #206 (distinct inequalities, rerun on mprime and four HTG domains only) and #209 with #217 (one-shot on a partial grounding). #238 drops the 10 opt resources problems with no class to collapse, so their rows are gone rather than stale. #239 finds symmetries before grounding on every track, which only the HTG rows did before. #223 adds the Powerlifted rows, #226 the rnd-g rows. #225 adds LMcut with symmetry pruning, whose HTG rows on the 177 ungroundable problems are copies of LMcut's. #227 adds LAMA with symmetry pruning, whose HTG rows there are copies of LAMA's. #245 rescans the IPC classes and reruns the IPC baselines on the new lists. #229 reruns every row that was stale on broadwell from main at #245, every class. Its HTG ASP rows cover the 266 problems Fast Downward can ground, and its rows on the other 177 are copies of LAMA's and LMcut's. #252 adds LAMA and LMcut with symmetry pruning under our abstraction (FD⁺ᵅ). The others since then are refactors or touch no track. Fast Downward has not moved since #12, so the LAMA and LMcut rows hold on any commit. Broadwell is the default partition since 2026-11-25, so every row that ran on sunnycove is stale.

| Status | Meaning |
|---|---|
| ✅ **current** | latest relevant code, every class, on broadwell |
| ⚠️ **partly stale** | latest relevant code, but only the best class or partly on sunnycove |
| ❌ **stale** | lacks a result-changing PR on some rows, or ran on sunnycove |

| Classes | Meaning |
|---|---|
| all | every class `classes.txt` lists |
| best | one class per problem, the best of an earlier run |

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
