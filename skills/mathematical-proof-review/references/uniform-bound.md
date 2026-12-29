# Which variable does the bound depend on?

**Draft.** “Each function $f_n$ is continuous on $[0,1]$. By compactness there is a constant $C$ with $|f_n(x)|\le C$ for all $n$ and $x$.”

**What follows.** Fix an integer $n\ge 1$. Continuity and compactness give a finite maximum

$$
C_n=\max_{x\in[0,1]} |f_n(x)|.
$$

The index $n$ was fixed when we took the maximum. The next step would require a single finite upper bound for the numbers $C_n$.

**What fails.** Take $f_n(x)=nx$. Then $C_n=n$. The proposed uniform bound is false, although each of the separate bounds is valid.

**One possible repair.** Retain continuity on $[0,1]$. Suppose the functions are differentiable on $(0,1)$ and satisfy $|f_n(0)|\le A$ and $|f'_n(x)|\le B$ for fixed nonnegative $A,B$, independent of $n$. For each $x>0$, the mean value theorem gives a point $\xi\in(0,x)$ with

$$
|f_n(x)|\le |f_n(0)|+x|f'_n(\xi)|\le A+B.
$$

At $x=0$ the bound $|f_n(0)|\le A$ suffices. This proof gives a uniform bound under the **additional hypotheses**. Before using it, check that the family in the original problem satisfies them. If a later line only needs a bound for one fixed $n$, the original estimate with $C_n$ suffices.

## Does a bound at each point suffice?

Suppose now that for each $x\in[0,1]$ a finite bound works at $x$ for every index $n$. Can compactness give one bound for all $x$ and $n$?

For integers $n\ge 1$, consider the continuous functions

$$
g_n(x)=\frac{n^2x}{1+n^2x^2},\qquad 0\le x\le 1.
$$

At $x=0$ every value is zero. For fixed $x>0$ we have

$$
0\le g_n(x)\le\frac{n^2x}{n^2x^2}=\frac1x.
$$

**Test a moving point.** At $x=1/n$ the two terms in the denominator are equal, and $g_n(1/n)=n/2$. Every neighborhood of zero contains $1/n$ for all sufficiently large $n$. Thus no finite bound works throughout that neighborhood for every $n$.

For comparison, divide each function by $n$. Since $(nx-1)^2\ge 0$ gives $2nx\le 1+n^2x^2$, we get

$$
0\le \frac{g_n(x)}{n}=\frac{nx}{1+n^2x^2}\le\frac12.
$$

Equality holds on the right at $x=1/n$. The maximizing point moves in both examples. The maximum is $n/2$ for $g_n$ and $1/2$ for $g_n/n$.

**When does a finite subcover help?** Let $f_n$ be a sequence of real functions on $[0,1]$. Suppose each $x$ has a neighborhood $U_x$ open in $[0,1]$ and a finite constant $M_x$ such that

$$
|f_n(y)|\le M_x\qquad(y\in U_x,\ n\ge 1).
$$

Compactness gives finitely many neighborhoods $U_{x_1},\ldots,U_{x_m}$ covering $[0,1]$. Given $y$, choose $j$ with $y\in U_{x_j}$. Then $|f_n(y)|\le M_{x_j}\le\max_{1\le i\le m}M_{x_i}$ for every $n$. The last bound is independent of both $y$ and $n$.

For the family $g_n$, fix $n$ first. Since $g_n(0)=0$, continuity gives a neighborhood $U_n$ of zero on which $g_n<1$. No single neighborhood works for all $n$, since $g_n(1/n)>1$ for $n>2$ and $1/n\to 0$.
