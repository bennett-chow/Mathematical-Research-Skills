# Which claim does the counterexample refute?

Let $f$ be a continuously differentiable real function on a neighborhood of $[-1,1]$. Assume $f(-1)>0>f(1)$ and $f'(x)<0$ throughout the interval.

**Established result.** There is exactly one zero in $(-1,1)$. The intermediate value theorem gives a zero. The mean value theorem makes $f$ strictly decreasing, so it cannot have two zeros.

**Proposed argument using Newton’s method.** Start at $x_0=-1$. Draw the tangent line at $(x_n,f(x_n))$. Its intersection with the horizontal axis has first coordinate

$$
x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.
$$

Assume in addition that every iterate stays in $[-1,1]$. The proposal claims that the sequence must then converge to the unique zero.

**Try the review.** The draft says, “The iterates stay in a compact interval. Any limit must be the unique zero, so the sequence converges.” What can you conclude if the whole sequence converges? What changes if only a subsequence converges? Try the first two steps with $f(x)=x^3-5x$ before reading on.

## What the calculation proves

Rearrange the iteration to get

$$
f(x_n)=f'(x_n)(x_n-x_{n+1}).
$$

If $x_n$ converges to $a$, then $x_{n+1}$ also converges to $a$. The right side tends to zero since $f'$ is bounded on the interval. Continuity gives $f(a)=0$.

Compactness gives a convergent subsequence $x_{n_k}$. The formula pairs each term with its **immediate successor** $x_{n_k+1}$. The next term of the subsequence is $x_{n_{k+1}}$. These two indices can differ. To pass to the limit as above, we still need to know that the immediate successors converge to the same point.

## A zero the iteration misses

For $f(x)=x^3-5x$, we have $f(-1)=4$, $f(1)=-4$ and $f'(x)=3x^2-5\le -2$ on the interval. The unique zero is $0$. Both endpoint derivatives equal $-2$, so

$$
x_1=-1-\frac{4}{-2}=1,
\qquad
x_2=1-\frac{-4}{-2}=-1.
$$

The even terms all equal $-1$. Their immediate successors all equal $1$. The iteration stays in the interval forever.

For comparison, $g(x)=-4x$ has the same endpoint values and the same zero. Its tangent at $-1$ has slope $-4$, so Newton’s first step gives $-1-4/(-4)=0$. All subsequent terms equal zero.

**Review to accompany the proof.** The existence and uniqueness proof by the intermediate and mean value theorems stands. The cubic disproves the proposed convergence claim. A later argument that uses only the unique zero can proceed. A later calculation that uses convergence of the iterates needs a separate argument or a different method.
