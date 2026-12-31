# Can the two points move as the index grows?

For a real function $f$ on $[0,1]$ and $0<\alpha<1$, the Hölder seminorm of exponent $\alpha$ is

$$
[f]_\alpha=\sup_{0\le x<y\le 1}\frac{|f(y)-f(x)|}{(y-x)^\alpha}.
$$

**Question.** Suppose $u_n$ tends uniformly to zero and $[u_n]_{1/2}\le 1$ for every $n$. Must $[u_n]_{1/2}$ tend to zero?

For a fixed pair $x<y$, the numerator tends to zero and the denominator $\sqrt{y-x}$ stays positive and fixed. The quotient therefore tends to zero. The supremum allows the points to move closer together as $n$ grows.

## Where the inference fails

For integers $n\ge 1$, put $f_n(x)=\min\{nx,1/n\}$. Its maximum is $1/n$ and it is nonnegative, so $f_n$ tends uniformly to zero. The graph rises with slope $n$ until $x=1/n^2$ and is constant thereafter.

Take the two ends of the rising segment. The quotient there is

$$
\frac{|f_n(1/n^2)-f_n(0)|}{\sqrt{1/n^2}}=\frac{1/n}{1/n}=1.
$$

We still have to check the assumed upper bound. For any $0\le x<y\le 1$, write $h=y-x$ and $D=|f_n(y)-f_n(x)|$. The slope bound gives $D\le nh$ and the range gives $D\le 1/n$. Multiplying the bounds gives $D^2\le h$, so $D/\sqrt h\le 1$. Thus $[f_n]_{1/2}=1$ for every $n$.

## What would justify the next line?

For comparison, $g_n(x)=x/n$ has the same maximum. Its quotient is $\sqrt h/n\le 1/n$ for every pair, so $[g_n]_{1/2}\to 0$. This bound still works when the points depend on $n$.

If the next line needs only a fixed smaller exponent $0<\beta<1/2$, the original hypotheses suffice. Return to the sequence $u_n$ in the question. Write $A_n=\sup_{[0,1]}|u_n|$ and $D_n=|u_n(y)-u_n(x)|$. The triangle inequality gives $D_n\le 2A_n$, while the seminorm bound gives $D_n/\sqrt h\le 1$. Hence

$$
\frac{D_n}{h^\beta}
= D_n^{1-2\beta}\left(\frac{D_n}{\sqrt h}\right)^{2\beta}
\le (2A_n)^{1-2\beta}.
$$

The right side tends to zero independently of the pair, so $[u_n]_\beta\to 0$. At $\beta=1/2$ the positive power of $A_n$ disappears. Check which exponent the application actually uses before accepting this repair.

## Can the exponent vary with the index?

Suppose $u_n\to 0$ uniformly on $[0,1]$ with $[u_n]_{1/2}\le 1$. Let $0<\beta_n<1/2$ for every $n$. If $\beta_n\le b$ for a fixed $b<1/2$, then $[u_n]_{\beta_n}\to 0$. Indeed, for any distance $0<h\le 1$ we have $h^{\beta_n}\ge h^b$, so $[u_n]_{\beta_n}\le [u_n]_b\to 0$.

**What if $\beta_n$ approaches $1/2$?** For $f_n(x)=\min\{nx,1/n\}$ we can compute the exact seminorm. For $0\le x<y\le 1$, put $h=y-x$ and $D=|f_n(y)-f_n(x)|$. The range gives $D\le 1/n$, and the earlier estimate gives $D/\sqrt h\le 1$. Thus

$$
\frac{D}{h^{\beta_n}}
=D^{1-2\beta_n}\left(\frac{D}{\sqrt h}\right)^{2\beta_n}
\le (1/n)^{1-2\beta_n}.
$$

The pair $0,1/n^2$ gives equality in both bounds. Writing $\delta_n=1-2\beta_n$ for the exponent of $1/n$, we get

$$
[f_n]_{\beta_n}=n^{-\delta_n}=\exp(-\delta_n\log n).
$$

For $n\ge 3$ compare two choices, both with $\beta_n\to 1/2$.

- If $\delta_n=1/\log n$, the seminorm stays at $e^{-1}$.
- If $\delta_n=1/\sqrt{\log n}$, the seminorm is $e^{-\sqrt{\log n}}\to 0$.

Thus $[f_n]_{\beta_n}\to 0$ exactly when $\delta_n\log n\to\infty$.

**What if the upper bound fails to tend to zero?** Take $g_n(x)=x/n$ and $\delta_n=1/\log n$. Since $\sup_{[0,1]}|g_n|=1/n$, the general upper bound is

$$
(2/n)^{1/\log n}=\exp\left(\frac{\log 2}{\log n}-1\right)\to e^{-1}.
$$

Yet the quotient for $g_n$ is $h^{1-\beta_n}/n$, largest at $h=1$. Thus $[g_n]_{\beta_n}=1/n\to 0$. For $f_n$ it was the quotient $e^{-1}$ at the pair $0,1/n^2$ that disproved convergence to zero.
