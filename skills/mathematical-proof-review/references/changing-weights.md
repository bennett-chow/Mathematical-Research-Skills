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

When reviewing a change of weights, check whether the product on the right tends to zero. A uniform bound on $\sum_x s_n(x)^2/p_n(x)$ suffices when the mean square tends to zero. To check the direction of the ratio, take $f(x)=q(x)/p(x)$. Then $E_q(|f|)$ and $E_p(f^2)$ both equal $\sum_x q(x)^2/p(x)$, so equality holds in the estimate.
