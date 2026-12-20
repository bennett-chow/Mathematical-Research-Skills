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

If the next line needs only a smaller exponent $0<\beta<1/2$, the original hypotheses suffice. Return to the sequence $u_n$ in the question. Write $A_n=\sup_{[0,1]}|u_n|$ and $D_n=|u_n(y)-u_n(x)|$. The triangle inequality gives $D_n\le 2A_n$, while the seminorm bound gives $D_n/\sqrt h\le 1$. Hence

$$
\frac{D_n}{h^\beta}
= D_n^{1-2\beta}\left(\frac{D_n}{\sqrt h}\right)^{2\beta}
\le (2A_n)^{1-2\beta}.
$$

The right side tends to zero independently of the pair, so $[u_n]_\beta\to 0$. At $\beta=1/2$ the positive power of $A_n$ disappears. Check which exponent the application actually uses before accepting this repair.
