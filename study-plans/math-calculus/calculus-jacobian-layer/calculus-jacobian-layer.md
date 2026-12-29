# Sensitivity of a sigmoid layer

Two neurons can have identical weights and very different responses to the same input change. A bias can put one neuron near the middle of its sigmoid and the other on an almost flat tail.

## What one entry measures

A layer with $d$ inputs and $m$ outputs has an $m$ by $d$ **Jacobian**. Entry $J_{ij}$ measures how fast output $i$ changes when only input $j$ moves.

A small increase in that input passes through two stages at neuron $i$. Its weight determines the change in the preactivation $z_i$. The local sigmoid slope then converts that change into an output response. If the output is $s_i$, the slope is $s_i(1-s_i)$. It is largest at the midpoint and approaches zero near either extreme.

## Comparing two neurons

Imagine that an input has weight $2$ in two neurons. Their outputs at the current point are $0.5$ and $0.9$. Their sigmoid slopes are $0.25$ and $0.09$. For a change of $0.01$ in the input, the predicted output changes are

$$
0.25(2)(0.01)=0.005,
$$

$$
0.09(2)(0.01)=0.0018.
$$

Each neuron's slope affects every weight entering that neuron. A bias has zero derivative with respect to the input, yet changing the bias can change the entire row of sensitivities.

## A numerical check sees a column

Moving one input slightly in opposite directions gives two complete output vectors. Their difference, divided by the distance between the two input points, estimates one column of the Jacobian. This is a useful way to catch a transposed result even when input and output dimensions match.

The central estimate cancels the leading curvature term for a smooth function. In a saturated neuron, the two outputs can round to the same number. Near zero, an absolute discrepancy is more informative than a relative error divided by an almost vanishing slope.