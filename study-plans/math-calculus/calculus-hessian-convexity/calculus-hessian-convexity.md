# Curvature of a least-squares loss

Two sets of regression weights can produce identical predictions. When this happens, moving between them leaves the loss flat. A **Hessian** records curvature, so its spectrum can distinguish a flat direction from one that bends downward.

## A line through weight space

Let $r=Xw-y$ be the residual vector for $n$ observations. Moving the weights a distance $t$ along a unit direction $v$ changes the residual to $r+tXv$. Expanding the squared length gives

$$
L(w+tv)=L(w)+at+bt^2,
$$

where $a=r^\top Xv/n$ and $b=\|Xv\|^2/(2n)$. The second derivative along this line is twice $b$.

$$
v^\top H v=\frac{\|Xv\|^2}{n}
$$

The labels influence the slope through $r$, but they disappear from the curvature. The right side cannot be negative for any direction. This is the meaning of **positive semidefinite** for a symmetric matrix.

## A flat direction in two features

Suppose the two rows of the feature matrix are $(1,1)$ and $(2,2)$. Adding one unit to the first weight and subtracting one from the second changes neither prediction. The Hessian is

$$
H=\begin{pmatrix}
2.5 & 2.5 \\
2.5 & 2.5
\end{pmatrix}.
$$

The vector $(1,-1)$ has eigenvalue zero. In the perpendicular direction $(1,1)$ the eigenvalue is $5$. The loss is convex even though the best weights are not unique. Independent feature columns would make every nonzero direction curve upward.

## Interpreting a small negative eigenvalue

A symmetric Hessian has real eigenvalues. Each is the curvature along a corresponding unit eigenvector. The smallest one captures the least upward bend.

Floating-point calculations can turn an exact zero into a tiny negative value. A tolerance accounts for that uncertainty. Its role is to distinguish numerical noise from meaningful negative curvature, while leaving the reported eigenvalues intact.