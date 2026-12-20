# A maximum principle, before and after revision

## A compressed draft

> Clearly the maximum cannot increase, since at a maximum the Laplacian has the right sign. The result follows after multiplying by the integrating factor.

Which function has a maximum? What does the integrating factor cancel? Even if we know the maximizing point at one time, it may move as time varies.

## A revision for the reader

Let $M$ be a nonempty compact Riemannian manifold without boundary, with a fixed metric. Write $\Delta=\operatorname{div}\nabla$ for the Laplacian. With this sign convention $\Delta f\leq 0$ at a spatial maximum of a smooth function $f$.

Let $T>0$ and let $u$ be smooth on $M\times[0,T]$. Suppose that for a constant $c\in\mathbb R$,

$$
\partial_t u\leq \Delta u + c u.
$$

**Upper bound for $u$.** If $A=\max_{x\in M}u(x,0)$ is the initial maximum, then

$$
u(x,t)\leq e^{ct} A \qquad (x\in M,\ 0\leq t\leq T).
$$

The spatially constant solution $u(x,t)=A e^{ct}$ gives equality. It suggests dividing by $e^{ct}$ to remove the term $cu$.

### Proof of the upper bound

Put $v(x,t)=e^{-ct}u(x,t)$. When we differentiate in time we hold $x$ fixed. The factor $e^{-ct}$ has no spatial derivatives, so

$$
\partial_t v=e^{-ct}(\partial_t u-cu)
\leq e^{-ct}\Delta u=\Delta v.
$$

We want to show that $v$ never exceeds its initial maximum. At a positive-time maximum the inequality for $v$ could still be an equality. To get a strict inequality, we subtract a small multiple of time. Fix $\varepsilon>0$ and put $w(x,t)=v(x,t)-\varepsilon t$. Then

$$
\partial_t w-\Delta w=\partial_t v-\Delta v-\varepsilon\leq-\varepsilon<0.
$$

By compactness, $w$ attains its maximum on $M\times[0,T]$ at some $(p,s)$. Suppose $s>0$.

* At the spatial maximum of $w(\cdot,s)$, the Hessian is negative semidefinite. Its trace is $\Delta w(p,s)\leq 0$. Here we use the absence of a spatial boundary.
* Hold $p$ fixed. For $0<h<s$ we have $w(p,s)\geq w(p,s-h)$. Divide the difference by $h$ and let $h$ decrease to zero. This gives $\partial_t w(p,s)\geq 0$, even if $s=T$.

Together these inequalities give $\partial_t w(p,s)-\Delta w(p,s)\geq 0$, contradicting the strict inequality. Thus $s=0$ and

$$
e^{-ct}u(x,t)-\varepsilon t=w(x,t)\leq\max_{y\in M}w(y,0)=A.
$$

Let $\varepsilon$ decrease to zero and multiply by $e^{ct}>0$ to obtain the claimed bound.

## Why hold the point fixed?

Let $M$ be compact and $w$ smooth on $M\times[0,T]$. Suppose $w$ attains its maximum over this whole set at $(p,s)$ with $s>0$. For $0<h<s$ we have

$$
w(p,s-h)\le \max_{y\in M}w(y,s-h)\le w(p,s).
$$

The second inequality uses the maximum over **space and time**. The first holds even if a different point maximizes $w$ at time $s-h$. Subtract the leftmost term from the rightmost one and divide by $h$. Letting $h$ decrease to zero gives $\partial_t w(p,s)\ge 0$ with $p$ held fixed.

Could we instead differentiate the spatial maximum? It can fail to be differentiable even for a smooth function satisfying a strict heat inequality.

On the unit circle, let $x$ be the angle in radians and take $0\le t\le 2$. Put $f(x,t)=(t-1)\cos x-3t$. Since $\partial_t f=\cos x-3$ and $\partial_x^2 f=-(t-1)\cos x$,

$$
\partial_t f-\partial_x^2 f=t\cos x-3\le -1.
$$

For $t<1$ the coefficient of $\cos x$ is negative, so the maximum occurs at $x=\pi$. For $t>1$ the coefficient is positive, so the maximum occurs at $x=0$. At $t=1$ every point maximizes $f$. Thus the spatial maximum is

$$
m(t)=\max_x f(x,t)=|t-1|-3t.
$$

At $t=1$ its left derivative is $-4$ and its right derivative is $-2$. The maximum decreases throughout the interval, even though $m'(1)$ does not exist.

A moving maximizing point can also give a smooth maximum. On the same circle take $g(x,t)=\cos(x-t)-3t$. Again $\partial_t g-\partial_x^2g=\sin(x-t)+\cos(x-t)-3\le -1$. The maximum occurs at $x=t$ modulo $2\pi$, where $\cos(x-t)=1$. Its value is $1-3t$.

## A question for the reader

Where could the proof fail in the presence of a spatial boundary? On $[0,1]$ with the usual metric, take $c=0$ and $u(x,t)=x^2+2t$. Then $\partial_tu=\partial_x^2u=2$, yet the maximum is $1+2t$. At the boundary point $x=1$ the second derivative is positive even though the spatial maximum occurs there.

## What the revision supplied

The key choice is a single maximum of $w$ in space and time. It avoids differentiating a moving maximum. The term $-\varepsilon t$ gives the strict sign needed for a contradiction. The final line returns to the quantity we set out to bound.
