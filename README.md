# A Candidate Counterexample to Ding and Tang's Conjecture on Block Counts from o-Polynomials

**JunHong Ong** · [@junhong128](https://github.com/junhong128)  
Computer science undergraduate, Georgia Institute of Technology · Independent research

**v0.1.0 · Candidate counterexample · Independent human review pending**  
Example recorded 16 December 2026 · Note prepared 19 December 2026

The [two tables](tables.txt) give o-polynomials over fields of orders 32 and 128. The calculation gives **482 distinct blocks of size 16 instead of 992**, and **8,066 distinct blocks of size 64 instead of 16,256**.

## The block count

Let $F=\mathbb F_q$ with $q=2^m$ and $m\ge 2$. An o-polynomial $f$ has degree less than $q$, permutes $F$, fixes 0 and 1, and makes

$$
x\longmapsto (f(x+t)+f(t))x^{q-2}
$$

a permutation for every $t\in F$. Both examples satisfy the normalization at 1, which the authors also discuss relaxing.

For $b,c\in F$ form $B_{f,b,c}=\{f(x)+bx+c:x\in F\}$. Retain sets of size $q/2$, counting each distinct set once. Ding and Tang conjecture that the count is $q(q-1)$ whenever $f(x)\ne(ax)^{2^h}$ for every $a\in F^\times$ and every $1\le h<m$ with $\gcd(h,m)=1$.

The target is [Conjecture 1, page 567](https://cse.hkust.edu.hk/faculty/cding/JOURNALS/amc211.pdf#page=11) of [*Infinite families of 3-designs from o-polynomials*, Adv. Math. Commun. 15(4) (2021), 557–573](https://doi.org/10.3934/amc.2020082), also [Conjecture 1, page 13 of the 2019 preprint, version 1](https://arxiv.org/pdf/1903.07375v1#page=13). The question immediately before the conjecture mentions $q(q-1)/2$. The counts found differ from that value too, which is 496 for $q=32$ and 8,128 for $q=128$. The table uses the formula in the numbered conjecture.

| $m$ | $q$ | Block size | Predicted | Distinct blocks |
|---:|---:|---:|---:|---:|
| 5 | 32 | 16 | 992 | **482** |
| 7 | 128 | 64 | 16,256 | **8,066** |

Both tables satisfy $f(x+1)=f(x)+1$. For example, the labels $(2,0)$ and $(2,3)$ give exactly the same block in the binary coordinates of the tables. The [derivation](derivation.md) explains why even one repetition suffices.

## How to check the result

- **By hand.** The [polynomial argument](derivation.md) checks the hypotheses and exhibits repeated blocks without computing the exact totals.
- **With Python.** Run `python3 check_blocks.py` and compare the [output](check-output.txt). The script counts distinct sets directly.
- **By translation orbits.** Run `python3 checks/check_translates.py` and compare the [output](checks/translate-output.txt). This recovers both counts by grouping images that differ by a translation.
- **With the original Python calculation.** The [geometric check](checks/check_payne_g.py) and its [recorded output](checks/check_m7_0x89.txt) give the larger example in another field basis.

The programs use only the standard library, with Python 3.9 or later and assertions enabled. See [computational methods](method.md) for reproduction details.

## Scope and review status

These examples address the number of distinct blocks. The hypothesis of Theorem 25 requires the full count, so the examples do not contradict that theorem. This note makes no assertion about priority.

The wording was compared with the published paper and arXiv version 1. The later checks were performed with the proposed result visible. Two searches for earlier results, the last on 19 December 2026, found none addressing this failure. The related note [*Affine Stabilizers of Two O-Monomial Value Sets*](https://doi.org/10.5281/zenodo.22297838) treats two monomial families in Conjecture 2. Independent human review remains open.

## Use of AI

Claude Opus 5.5, Claude Mythos 5.2 and Codex (GPT-6) agents assisted with identifying the counterexample, computational verification, and developing the mathematical arguments.
