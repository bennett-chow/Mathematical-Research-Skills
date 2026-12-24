# Which weight goes in the denominator?

For a probability distribution $p$ on a finite set, write $E_p f=\sum_x p(x)f(x)$ for the average of a real function $f$. For an event $S$, write $p(S)$ for the sum of the probabilities of its outcomes.

**Question.** Let $f_n$ be real functions and $p_n$ probability distributions on the same finite set. Suppose the mean square $E_{p_n}(f_n^2)$ tends to zero. If another distribution $s_n$ satisfies $|s_n(S)-p_n(S)|\to 0$ for every event $S$, must $E_{s_n}(|f_n|)$ tend to zero?

## Test the event where the function is large

Take two outcomes $A$ and $B$. For integers $n\ge 2$, put $f_n(A)=n$ and $f_n(B)=0$. Give $A$ probability $p_n(A)=1/n^4$ and give $B$ the remaining probability. Then

$$
E_{p_n}(f_n^2)=\frac{n^2}{n^4}=\frac{1}{n^2}.
$$

Keep $f_n$ fixed and try two choices for $s_n$.

| Probability of $A$ | Average of $\lvert f_n\rvert$ |
| --- | --- |
| $q_n(A)=1/n^2$ | $n/n^2=1/n$ |
| $r_n(A)=1/n$ | $n/n=1$ |

All three distributions give $A$ probability tending to zero and $B$ probability tending to one. They agree in the limit on every event. The average under $r_n$ still equals one because $f_n(A)=1/r_n(A)$.

## What would justify the inference?

Let $p$ be the distribution under which we know the mean square, with $p(x)>0$ for every outcome. Let $q$ be the distribution under which we need the average. To use Cauchy–Schwarz, put $\sqrt{p(x)}$ next to $|f(x)|$. This puts the same factor in the denominator of the other term.

$$
\begin{aligned}
(E_q(|f|))^2
&=\left(\sum_x \sqrt{p(x)}\,|f(x)|\,\frac{q(x)}{\sqrt{p(x)}}\right)^2\\
&\le E_p(f^2) \sum_x \frac{q(x)^2}{p(x)}.
\end{aligned}
$$

For $q_n$ the sum on the right is

$$
\frac{(1/n^2)^2}{1/n^4}+\frac{(1-1/n^2)^2}{1-1/n^4}
=1+\frac{n^2-1}{n^2+1}<2.
$$

Thus $(E_{q_n}(|f_n|))^2\le 2/n^2$.

For $r_n$ the term at $A$ alone is $(1/n)^2/(1/n^4)=n^2$. Multiplying by the mean square $1/n^2$ leaves an upper bound of at least one. This alone leaves the question open. The counterexample comes from the exact average $E_{r_n}(|f_n|)=1$ in the table.

When reviewing a change of weights, check whether the product on the right tends to zero. For positive $p_n(x)$, a uniform bound on $\sum_x s_n(x)^2/p_n(x)$ suffices when the mean square tends to zero.

## What if a weight is zero?

Let $p$ and $q$ be probability distributions on the same finite set $X$. Write $E_p f=\sum_{x\in X}p(x)f(x)$ for the average under $p$. The **support** of $p$ is the set $S$ of outcomes $x$ with $p(x)>0$. For which $q$ is there a finite constant $C$ such that

$$
(E_q(|f|))^2\le C E_p(f^2)
$$

for **every** real function $f$ on $X$?

The estimate holds exactly when $q$ gives no mass outside $S$. In that case the smallest possible constant is

$$
C_{\min}=\sum_{x\in S}\frac{q(x)^2}{p(x)}.
$$

**Test one outcome.** If $p(a)=0$, take $f(a)=1$ and $f(x)=0$ elsewhere. The estimate would give $q(a)^2\le C\cdot 0$. Thus $q(a)=0$ is necessary. When both weights vanish, omit the term before dividing by $p(a)$.

**Check the constant.** Suppose $q$ vanishes outside $S$. The [Cauchy–Schwarz calculation](#what-would-justify-the-inference) applies on $S$ and gives the estimate with $C_{\min}$. To check both the direction of the ratio and the sharpness of the bound, take $f(x)=q(x)/p(x)$ on $S$ and zero elsewhere. Then

$$
E_q(|f|)=E_p(f^2)=C_{\min}.
$$

Since $q$ has total mass one, $C_{\min}>0$. Substitution gives $C_{\min}^2\le C C_{\min}$, hence $C\ge C_{\min}$.

**Try three outcomes.** Take $p=(1/2,1/2,0)$ and $q=(1,0,0)$. The best constant is $1^2/(1/2)=2$. Move a mass $\varepsilon$ from the first outcome to the third, with $0<\varepsilon<1$. For the new weights $(1-\varepsilon,0,\varepsilon)$, the function with values $(0,0,1)$ gives $\varepsilon^2$ on the left and zero on the right. No finite constant works, however small $\varepsilon$ is.

**What if we only need convergence for a given sequence?** With $\varepsilon=1/n$ for $n\ge 2$, the new average of $(0,0,1)$ tends to zero. For $(0,0,n)$ it stays equal to one. Both mean squares under $p$ are zero. Estimate the contribution from outside the support separately before applying Cauchy–Schwarz on $S$.
