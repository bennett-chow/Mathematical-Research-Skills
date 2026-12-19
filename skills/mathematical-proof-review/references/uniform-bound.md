# Which variable does the bound depend on?

**Draft.** “Each function $f_n$ is continuous on $[0,1]$. By compactness there is a constant $C$ with $|f_n(x)|\le C$ for all $n$ and $x$.”

**What follows.** Fix an integer $n\ge 1$. Continuity and compactness give a finite maximum

$$
C_n=\max_{x\in[0,1]} |f_n(x)|.
$$

The index $n$ was fixed when we took the maximum. The next step would require a single finite upper bound for the numbers $C_n$.

**What fails.** Take $f_n(x)=nx$. Then $C_n=n$. The proposed uniform bound is false, although each of the separate bounds is valid.

**One possible repair.** Suppose the functions are differentiable on $(0,1)$ and satisfy $|f_n(0)|\le A$ and $|f'_n(x)|\le B$ for fixed nonnegative $A,B$, independent of $n$. For each $x>0$, the mean value theorem gives a point $\xi\in(0,x)$ with

$$
|f_n(x)|\le |f_n(0)|+x|f'_n(\xi)|\le A+B.
$$

At $x=0$ the first assumption suffices. This proof gives a uniform bound under the **additional hypotheses**. Before using it, check that the family in the original problem satisfies them. If a later line only needs a bound for one fixed $n$, the original estimate with $C_n$ suffices.
