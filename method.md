# Computational checks

[Return to the note](README.md) · [Written derivation](derivation.md) · [Input tables](tables.txt)

The programs count sets of field elements. Equal sets count once even if they arise from different coefficients. The checks share the field sizes and the mathematical specification of the examples. The proposed values were known during preparation of this note.

## 1. Counting distinct sets

Run `python3 check_blocks.py` with Python 3.9 or later and assertions enabled. The [script](check_blocks.py) uses the standard library. Compare the [saved output](check-output.txt).

The input is a copy of each value table, with bit $i$ giving the coefficient of $T^i$. The moduli over $\mathbb F_2$ are $T^5+T^2+1$ and $T^7+T+1$. Addition is exclusive or. The script builds a multiplication table by shifting and reducing and checks that every nonzero multiplier permutes the field. This also checks the quotient is a field. Every table represents a unique polynomial of degree below $q$ by interpolation.

The [Segre example in Corollary 30](https://cse.hkust.edu.hk/faculty/cding/JOURNALS/amc211.pdf#page=14) at $q=32$ gives 992 sets. The program requires $x^3$ to fail the slope test and $x^2$ to fail the exclusion test. It then checks each supplied table is a permutation fixing 0 and 1. At each $t$ it computes all the transformed values in Theorem 4, using inverse zero by convention at zero. It tests every allowed Frobenius exponent by repeated squaring. If $f(x)=(ax)^{2^h}$, substitution at 1 forces $a=1$ because squaring is bijective.

For each $b$ the program collects the distinct outputs of $f(x)+bx$. It checks their number before translating by each $c$. A bit at position $y$ records membership of $y$ in the translated set. The resulting integer encodes the block exactly. Counting different integers gives the two totals.

## 2. Translation orbits

Run `python3 checks/check_translates.py` and compare the [saved output](checks/translate-output.txt). The [second script](checks/check_translates.py) builds logarithm tables by checking a full cycle of powers of $T$. It reconstructs the Payne table from $P(u^6)=u^5+u^3+u$ and the proposed table from the substitution in the derivation. The standard Payne table gives the full count in each field. The identity function is rejected.

The script verifies normalization, permutation and nonadditivity. Every excluded power is additive. For every nonzero $b$ it requires all nonempty fibers to have size two. At a fixed input $t$, this gives exactly one other argument with each prescribed nonzero slope from $t$, as required by Theorem 4.

For a slope image $S$, all its translates containing 0 are $S+t$ with $t\in S$. The least sorted tuple among these translates identifies its entire translation orbit. If this tuple occurs $d$ times, then exactly $d$ translations fix $S$, since the translations to any particular image differ precisely by its stabilizer. Thus one adds $q/d$ once per distinct least tuple. This method never stores the full list of translated blocks.

## 3. Original geometric computation

Run `python3 checks/check_payne_g.py 7 0x89` and compare the [recorded output](checks/check_m7_0x89.txt). The [original script](checks/check_payne_g.py) uses $T^7+T^3+1$ for this run. It maps the projective points of the Payne hyperoval by $(X,Y,Z)\mapsto(X+Y,Y,Y+Z)$ and reads off the affine graph. It checks the intersection sizes against every projective line and counts distinct images using sets. The original control gives 16,256 blocks for the untransformed Payne polynomial.

The labels in the two bases need not agree. A field isomorphism fixes the binary coefficients in the formula for $g$ and permutes the inputs, coefficient labels and outputs. It preserves equality of blocks. This explains why the counts can be compared directly.
