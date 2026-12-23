# Can we use the rounded difference as a lower bound?

Let $x$ and $y$ be real numbers. Rounding each to the nearest hundredth gives $1.73$ and $1.41$, respectively. A proof uses $x-y\ge 0.32$ because $1.73-1.41=0.32$. The next step only needs $x-y\ge 0.31$.

**Try the review.** Which inequality follows from the rounding information alone? Can you decide both inequalities when $x=\sqrt{3}$ and $y=\sqrt{2}$?

## Which endpoints give a lower bound?

Writing $x\approx 1.73$ alone would give no error bound. Here we know that each value was rounded to the nearest hundredth, so each error is at most half a hundredth, or $0.005$, in absolute value. Thus

$$
1.725\le x\le 1.735,\qquad 1.405\le y\le 1.415.
$$

The difference decreases when $x$ decreases or $y$ increases. Taking the lower endpoint for $x$ and the upper endpoint for $y$ gives

$$
x-y\ge 1.725-1.415=0.31.
$$

The two rounding errors can add when we subtract. The lower bound holds regardless of how ties are rounded.

## What if the exact values are known?

For $x=\sqrt{3}$ and $y=\sqrt{2}$, squaring positive numbers gives

$$
1.73^2<3<1.735^2,\qquad 1.41^2<2<1.415^2.
$$

These numbers round as stated. To test the stronger bound, use $(x-y)(x+y)=3-2=1$. Since $x+y>1.73+1.41=3.14$,

$$
x-y=\frac{1}{x+y}<\frac{1}{3.14}<0.32.
$$

The last comparison follows from $3.14\cdot 0.32=1.0048>1$.

For comparison, $x=1.734$ and $y=1.411$ round to the same hundredths, but $x-y=0.323>0.32$.

**Review to accompany the proof.** Replace the claimed lower bound of $0.32$ by the calculation giving $0.31$. The next step still follows. For the square roots, any later step that needs the full $0.32$ must be reconsidered.
