# A repetition in the two block lists

[Return to the note](README.md) · [Input tables](tables.txt) · [Computational checks](method.md)

This proposed argument checks the failure of the predicted count in the two fields. The exact counts are separate computations.

## 1. The polynomials

Use the following exponents, with $P(x)=\sum_{e\in E}x^e$.

| $q$ | $E$ |
|---:|---|
| 32 | $6,16,26$ |
| 128 | $22,64,106$ |

These are $5/6,1/2,1/6$ reduced modulo $q-1$. By [Ding and Tang, Theorem 16](https://cse.hkust.edu.hk/faculty/cding/JOURNALS/amc211.pdf#page=6), $P$ is the Payne o-polynomial. Apply the two operations of [Theorem 8](https://cse.hkust.edu.hk/faculty/cding/JOURNALS/amc211.pdf#page=5) in succession, replacing $P(x)$ by $P(x+1)+1$ and then replacing that function $h$ by $xh(x^{q-2})$. This gives the o-polynomial

$$
g(x)=x+\sum_{e\in E}x^e(x+1)^{q-e}.
$$

To check the displayed expression, use the identity $P(u)=uP(1/u)$ for $u\ne0$, which follows by pairing exponents modulo $q-1$ under $e\mapsto1-e$. Then $g(x)=x+(x+1)P(x/(x+1))$ for $x\ne1$, and $g(1)=1$.

For $x\ne1$, multiply each summand by $(x+1)^{q-1}=1$ to clear its denominator. At $x=1$ every summand in the resulting sum vanishes. This gives the displayed polynomial at every point.

Reduce $x^q$ to $x$ to get degree below $q$. The term of degree 6 at $q=32$, or degree 22 at $q=128$, has coefficient one. It comes only from the smallest exponent. Neither 6 nor 22 is a power of two, so neither reduced polynomial is an excluded monomial. Two different polynomials of degree below $q$ cannot agree at all $q$ field elements.

## 2. Two labels for the same set

For $x\notin\{0,1\}$ the fractions $x/(x+1)$ and $(x+1)/x$ are reciprocal. The identity for $P$ gives $g(x+1)=g(x)+1$. The values at 0 and 1 give the same equality there.

By [Theorem 10](https://cse.hkust.edu.hk/faculty/cding/JOURNALS/amc211.pdf#page=5), every $g(x)+bx$ for $b\ne0$ is two-to-one. With $b=0$ the image is the whole field. Thus exactly $q(q-1)$ labels give half-size blocks. In the block with $b=2$ and $c=0$, replacing $x$ by $x+1$ translates every output by $1+2=3$ in the given basis. This permutes the inputs, so the labels $(2,0)$ and $(2,3)$ have the same image. There are strictly fewer distinct blocks than eligible labels.
