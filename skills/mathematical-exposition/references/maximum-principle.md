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

[Proof of the upper bound](#proof-of-the-upper-bound) · [Which maximum is nonincreasing?](#which-maximum-is-nonincreasing) · [Which bound on the coefficient do we use?](#which-bound-on-the-coefficient-do-we-use)

### Proof of the upper bound

Let $A$ be the initial maximum of $u$. The spatially constant solution $A e^{ct}$ gives equality in the [upper bound](#a-revision-for-the-reader). This suggests dividing $u$ by $e^{ct}$. Put $v(x,t)=e^{-ct}u(x,t)$. Hold $x$ fixed when differentiating in time. Since $\partial_t u\leq\Delta u+cu$ and $e^{-ct}$ is constant in space,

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

## Which maximum is nonincreasing?

Under the [hypotheses of the upper bound](#a-revision-for-the-reader), write $B(t)=\max_{x\in M}u(x,t)$ for the spatial maximum. The quantity $e^{-ct}B(t)$ is nonincreasing. The maximum $B(t)$ itself can increase. For $c=-1$ take $u(x,t)=-e^{-t}$. Then $\Delta u=0$ and $\partial_t u=e^{-t}=-u$. Here $B(t)=-e^{-t}$ increases while $e^t B(t)=-1$ stays constant.

**Why compare two arbitrary times?** A bound by the initial value alone allows a function to decrease and then increase. For example, $b(t)=(t-1)^2$ on $[0,2]$ satisfies $b(t)\le b(0)=1$, yet $b(1)=0$ and $b(2)=1$.

Fix $0\le s<t\le T$. Set $q(x,\tau)=u(x,s+\tau)$ for $0\le\tau\le t-s$. At time $\tau$ the derivatives of $q$ are those of $u$ at time $s+\tau$, so $\partial_\tau q\le\Delta q+cq$. The initial maximum of $q$ is $B(s)$. Apply the [upper bound](#proof-of-the-upper-bound) at time $t-s$ and take the spatial maximum of $q(x,t-s)=u(x,t)$. We obtain

$$
B(t)\le e^{c(t-s)}B(s),\qquad e^{-ct}B(t)\le e^{-cs}B(s).
$$

The second inequality follows by multiplying the first by $e^{-ct}>0$. We never had to differentiate $B$.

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

## Which bound on the coefficient do we use?

Let $T>0$ and let $u$ be smooth on $M\times[0,T]$, where $M$ is a nonempty compact Riemannian manifold without boundary, with a fixed metric. Write $\Delta=\operatorname{div}\nabla$ and let $A=\max_{x\in M}u(x,0)$ be the initial maximum. Suppose the coefficient $c(x,t)$ has a constant upper bound $C$ and

$$
\partial_t u\le\Delta u+c(x,t)u.
$$

Then $u(x,t)\le e^{Ct}\max\{A,0\}$. If $A<0$ and we also have a constant lower bound $m\le c(x,t)$, then $u(x,t)\le e^{mt}A$. [Proof of both bounds](#proof-for-a-variable-coefficient)

**Why keep the zero?** The implication “$c\le C$, so $cu\le Cu$” requires a sign check. Multiplication by a negative $u$ reverses the inequality.

For $0\le t\le 1$ take $c(x,t)=-2t$ and $C=0$. The two spatially constant functions $u_\pm(x,t)=\pm e^{-t^2}$ satisfy $\Delta u_\pm=0$ and $\partial_t u_\pm=-2t u_\pm$. For $t>0$,

$$
u_+(x,t)=e^{-t^2}<1,\qquad
u_-(x,t)=-e^{-t^2}>-1.
$$

Thus $u_+$ stays below its initial maximum, while $u_-$ exceeds its own. For $u_-$, dropping the zero from the maximum would give the false bound $u_-\le -1$. The lower bound $m=-2$ gives $u_-\le -e^{-2t}$, which holds because $t^2\le 2t$ on $[0,1]$.

### Proof for a variable coefficient

Suppose $\partial_t u\le\Delta u+cu$ with $c\le C$ as in the [statement](#which-bound-on-the-coefficient-do-we-use). Let $A$ be the initial maximum of $u$. Put $v=e^{-Ct}u$ and $w=v-\varepsilon t$ for $\varepsilon>0$. Then

$$
\partial_t w-\Delta w
=e^{-Ct}(\partial_t u-\Delta u-Cu)-\varepsilon
\le (c-C)v-\varepsilon.
$$

Suppose $w$ exceeds $\max\{A,0\}$ somewhere. By compactness it attains its maximum on $M\times[0,T]$ at some $(p,s)$. Since $w(x,0)\le A$, we have $s>0$.

At this maximum $v(p,s)=w(p,s)+\varepsilon s>0$, so $(c-C)v-\varepsilon\le-\varepsilon<0$. Yet $\Delta w(p,s)\le 0$ and [holding $p$ fixed](#why-hold-the-point-fixed) gives $\partial_t w(p,s)\ge 0$. This contradiction proves $w\le\max\{A,0\}$. Let $\varepsilon$ decrease to zero and multiply by $e^{Ct}$ to get the first bound.

**If $A<0$ and $m\le c$**, compare $u$ with the negative function $\phi(t)=Ae^{mt}$. The difference $z=u-\phi$ has initial maximum zero. Since $\phi'=m\phi$ and $\Delta\phi=0$,

$$
\partial_t z-\Delta z\le cu-m\phi
=cz+(c-m)\phi\le cz.
$$

Here the lower bound gives $c-m\ge 0$ and $\phi<0$. The first bound applied to $z$ gives $z\le 0$, so $u\le Ae^{mt}$.

## A question for the reader

Where could the proof fail in the presence of a spatial boundary? On $[0,1]$ with the usual metric, take $c=0$ and $u(x,t)=x^2+2t$. Then $\partial_tu=\partial_x^2u=2$, yet the maximum is $1+2t$. At the boundary point $x=1$ the second derivative is positive even though the spatial maximum occurs there.

## What the revision supplied

The key choice is a single maximum of $w$ in space and time. It avoids differentiating a moving maximum. The term $-\varepsilon t$ gives the strict sign needed for a contradiction. Applying the bound again from time $s$ tells us exactly which maximum is nonincreasing.
