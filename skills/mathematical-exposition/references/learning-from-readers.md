# Learning from a reader's question

When an author asks you to learn from feedback, begin with the particular difficulty the reader encountered. Use only material shared for that purpose. Keep the conversation and its participants private.

1. **Locate the decision.** Did the author choose a name, omit a calculation, change a hypothesis or assume that the reader had just read an earlier section?
2. **Recover the reason.** What did the reader need to distinguish? A correction to a single example may suggest a general question. One person's preferred notation may simply belong to that chapter.
3. **Try a new example.** Replace the original setting and wording. Supply a sentence that resolves the difficulty. Try a second example in which the sentence would be false or unnecessary.
4. **Keep the useful question.** Add it to the relevant passage or checklist if it helps in another context. If the existing guide already answers it, improve the example or leave the guide alone.

## Example

A reader cannot tell whether an estimate proves monotonicity or constancy. An instruction such as “always explain more” gives the next author little help. A more useful question is *which line is an identity, and which line is a bound?* In [the square calculation](reading-an-estimate.md), the answer tells the author exactly what to say about equality.

For a second test, suppose $x'(t)=p(t)-p(t)$. Here the two terms really do cancel, so $x$ is constant on an interval. There is no reason to avoid the word “cancel” when the identity justifies it.

## What is under review?

Suppose a lesson on matrix products opens with “The following argument is under review.” Can a student use the theorem in the next exercise? Give the theorem and the proposed proof separate headings. Here is how the lesson might read after checking the proposal.

### Eigenvalues of two square matrix products

**Theorem.** Let $A$ and $B$ be real $n\times n$ matrices with $n\ge 1$. The products $AB$ and $BA$ have the same set of real eigenvalues. [Proof](#proof-for-square-matrices)

### Proof for square matrices

For square matrices $A$ and $B$ of the same size, let $v$ be an eigenvector of $AB$ with real eigenvalue $\lambda$. Thus $v\ne 0$ and $ABv=\lambda v$. Multiplying by $B$ gives

$$
BA(Bv)=B(ABv)=\lambda Bv.
$$

If $\lambda\ne 0$, then $Bv\ne 0$, since otherwise $ABv=0$ would contradict $\lambda v\ne 0$. Thus $Bv$ is an eigenvector of $BA$. Interchanging $A$ and $B$ gives the reverse implication.

A square matrix has eigenvalue zero precisely when its kernel contains a nonzero vector, or equivalently when its determinant vanishes. By multiplicativity of the determinant, $\det(AB)=\det(A)\det(B)=\det(BA)$, so zero is an eigenvalue of both products or of neither.

### Optional exercise on a failed shortcut

If $v$ is an eigenvector of $AB$ with eigenvalue zero, can we use $Bv$ as an eigenvector of $BA$ and omit the determinant argument? Try the identity matrix $A=I$ and the zero matrix $B=0$ of the same size. What fails?

**Check.** Both products are zero, so they still have the same eigenvalues. But $Bv=0$ for every $v$, and the zero vector cannot be an eigenvector.

**Change the dimensions.** Do $AB$ and $BA$ still have the same eigenvalues when $A$ and $B$ are rectangular? Let $B$ project the plane onto the first coordinate, $B(x,y)=x$, and let $A$ include the line in the plane by $A(t)=(t,0)$. Then

$$
AB(x,y)=(x,0),\qquad BA(t)=t.
$$

Now $AB$ sends $(0,1)$ to zero while $BA$ is the identity on the line. Only $AB$ has eigenvalue zero. The [argument for nonzero eigenvalues](#proof-for-square-matrices) still works because $ABv=\lambda v\ne 0$ forces $Bv\ne 0$.

## Can we choose the time after the point?

Let $u(x,t)$ be a real function of position $x$ and time $t$, both in $[0,1]$. Suppose a summary says “$u$ vanishes almost everywhere at every time.” The next line substitutes $t=x$. Can we conclude that $u(x,x)=0$ for almost every $x$?

Compare these two statements. A null set is a set of Lebesgue measure zero.

- **At each fixed time.** For every $t$ there is a null set $N_t$ such that $u(x,t)=0$ for all $x\notin N_t$.
- **One set of exceptional points for all times.** There is a null set $N$ such that for each $x\notin N$ we have $u(x,t)=0$ for every $t$.

The second statement lets us set $t=x$ once we have chosen $x\notin N$. The first alone does not. Take $u(x,t)=1$ when $x=t$ and $0$ otherwise. At each fixed time the only exception is $x=t$, yet $u(x,x)=1$ for every $x$.

**A more precise summary.** Suppose that for each fixed time $t$, $u(x,t)=0$ for almost every $x$. If $t\mapsto u(x,t)$ is continuous for almost every $x$, then outside one null set of points $x$, $u(x,t)=0$ for every $t$. [Proof](#one-exceptional-set-for-all-times)

### One exceptional set for all times

Let $u$ be a real function on $[0,1]^2$. By the continuity hypothesis, we can discard a null set of points $x$ so that $t\mapsto u(x,t)$ is continuous on $[0,1]$ for each remaining $x$. By the hypothesis at each fixed time, for each rational $q\in[0,1]$ the set $N_q$ of points $x$ where $u(x,q)\ne 0$ is null. Discard all these sets as well. Their union is null by countable subadditivity, since there are only countably many rational times.

Fix any remaining point $x$. For any $t\in[0,1]$, choose rational times $q_j$ in the interval tending to $t$. Continuity at this fixed $x$ gives

$$
u(x,t)=\lim_{j\to\infty}u(x,q_j)=0.
$$

In particular, $u(x,x)=0$ at every remaining point.

**Can we keep every point?** Take $u(x,t)=1$ when $x=1/2$ and $0$ otherwise. Every function of time $t\mapsto u(x,t)$ is constant, hence continuous. This time the single point $1/2$ is exceptional at every time.

## Before sharing the lesson

Preserve mathematical credit and respect confidentiality. Keep personal details, private examples, manuscript passages, correspondence, account information, identifying links and machine settings out of the guide. If the lesson depends on an unpublished discovery, leave it private. When in doubt, use a different elementary example.
