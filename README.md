# TensorTonic Solutions

Welcome to my TensorTonic solutions repository!

Here you'll find my solutions to various machine learning and deep learning problems from [TensorTonic](https://tensortonic.com).

## What is TensorTonic?

TensorTonic is a platform where you can implement core algorithms of Machine Learning from scratch.

This repository contains my personal solutions to these problems, automatically synchronized from the platform.

<!-- tensortonic:start -->
# Amansingh Bhatia's TensorTonic Solutions

Verified machine learning implementations completed on [TensorTonic](https://www.tensortonic.com/?utm_source=github&utm_medium=community&utm_campaign=solutions).

<p align="center">
  <img src="https://www.tensortonic.com/api/badge/aman_bhatia9327.svg" alt="TensorTonic Verified Solutions" width="100%" />
</p>

| Problem | Description |
|---|---|
| [Check a Product-Chain Gradient](https://www.tensortonic.com/problems/autograd-l01-gradient-check-product-chain?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compare analytic gradients with forward-difference estimates for a two-operation scalar graph. |
| [Hessian Matrix & Convexity of Linear Regression Loss](https://www.tensortonic.com/problems/calculus-hessian-convexity?utm_source=github&utm_medium=community&utm_campaign=solutions) | Construct the linear-regression loss Hessian and determine convexity from its eigenvalues. |
| [Jacobian of a Neural Network Layer](https://www.tensortonic.com/problems/calculus-jacobian-layer?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement Jacobian of a Neural Network Layer, and compute both analytically and via finite differences. |
| [Softmax Numerical Stability & Log-Sum-Exp](https://www.tensortonic.com/problems/calculus-softmax-stability?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement both naive softmax and the numerically stable version using the log-sum-exp trick. |
| [Hadamard Product](https://www.tensortonic.com/problems/la-hadamard-product?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute elementwise multiplication between two same-shaped NumPy matrices to produce their Hadamard product. |
| [Whitening Transform](https://www.tensortonic.com/problems/la-whitening?utm_source=github&utm_medium=community&utm_campaign=solutions) | Center and whiten a data matrix so the transformed features have zero mean and identity covariance. |
| [Implement Min-Max Normalization](https://www.tensortonic.com/problems/minmax-normalization?utm_source=github&utm_medium=community&utm_campaign=solutions) | Normalize each NumPy feature to the zero-to-one range with explicit handling for constant columns. |
| [Aggregation Functions](https://www.tensortonic.com/problems/numpy-aggregation?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute selected NumPy aggregation functions globally or along a requested axis using float64 values. |
| [Basic Indexing](https://www.tensortonic.com/problems/numpy-basic-indexing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Extract a rectangular NumPy subarray with row and column slice boundaries using standard basic indexing. |
| [Boolean Masking](https://www.tensortonic.com/problems/numpy-boolean-masking?utm_source=github&utm_medium=community&utm_campaign=solutions) | Build three filtered views of a 2D array: an element-level boolean mask, rows kept when any element exceeds a threshold. |
| [Column Scaling](https://www.tensortonic.com/problems/numpy-col-scaling?utm_source=github&utm_medium=community&utm_campaign=solutions) | Scale every column of a NumPy matrix by its aligned weight through broadcasting, without explicit Python loops. |
| [Fancy Indexing](https://www.tensortonic.com/problems/numpy-fancy-indexing?utm_source=github&utm_medium=community&utm_campaign=solutions) | Convert the data to float64 and return the array formed by selecting elements along that axis using integer array indexing. |
| [Filter and Extract](https://www.tensortonic.com/problems/numpy-filter-extract?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement Filter and Extract, and apply a boolean mask to select values strictly greater than threshold. |
| [Mutation Trap](https://www.tensortonic.com/problems/numpy-mutation-trap?utm_source=github&utm_medium=community&utm_campaign=solutions) | Extract an independent NumPy row copy, mutate it safely, and verify that the original array remains unchanged. |
| [Norm-Gated Linear Transform](https://www.tensortonic.com/problems/numpy-norm-gate?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the linear transform Z = X @ W, then zero out every row of Z whose L2 norm is strictly below the threshold. |
| [Normalize Columns](https://www.tensortonic.com/problems/numpy-normalize-columns?utm_source=github&utm_medium=community&utm_campaign=solutions) | Standardize each NumPy matrix column by subtracting its mean and dividing by its population standard deviation. |
| [Outer Sum](https://www.tensortonic.com/problems/numpy-outer-sum?utm_source=github&utm_medium=community&utm_campaign=solutions) | Compute the broadcasted outer sum of two NumPy vectors without loops, supporting different lengths and numeric values. |
| [Pairwise Differences](https://www.tensortonic.com/problems/numpy-pairwise-diff?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement Pairwise Differences, and compute the pairwise difference matrix without any Python loops. |
| [Reshaping Arrays](https://www.tensortonic.com/problems/numpy-reshape?utm_source=github&utm_medium=community&utm_campaign=solutions) | Transform a rectangular input into a NumPy float64 array using flattening, transposition, or a leading batch dimension. |
| [Row Extremes](https://www.tensortonic.com/problems/numpy-row-extremes?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement Row Extremes, using np.argmax(axis=1) to find the column index of the maximum value in each row. |
| [Row Scaling](https://www.tensortonic.com/problems/numpy-row-scaling?utm_source=github&utm_medium=community&utm_campaign=solutions) | Scale every row of a NumPy matrix by its aligned weight through broadcasting, without explicit Python loops. |
| [Sort and Argsort](https://www.tensortonic.com/problems/numpy-sort-argsort?utm_source=github&utm_medium=community&utm_campaign=solutions) | Return NumPy values sorted along a selected axis together with the indices that produce the same ordering. |
| [Tile and Diff](https://www.tensortonic.com/problems/numpy-tile-diff?utm_source=github&utm_medium=community&utm_campaign=solutions) | Tile a 2-D array vertically and return the tiled result alongside its row-wise finite differences, packed as a (2, m·reps, n) float64 array. |
| [Tensor Operations](https://www.tensortonic.com/problems/pytorch-tensor-arithmetic?utm_source=github&utm_medium=community&utm_campaign=solutions) | Perform common element-wise and matrix tensor operations: add, multiply, matmul, power, and max. |
| [Tensor Shape Manipulation](https://www.tensortonic.com/problems/pytorch-tensor-reshape?utm_source=github&utm_medium=community&utm_campaign=solutions) | Reshape tensors using three common PyTorch operations: flatten to collapse into 1D, squeeze to remove size-1 dimensions. |
| [Implement Sigmoid in NumPy](https://www.tensortonic.com/problems/sigmoid-numpy?utm_source=github&utm_medium=community&utm_campaign=solutions) | Implement a vectorized sigmoid activation in NumPy for scalars, lists, vectors, and matrices, including large positive and negative inputs. |
| [Implement z-Score Standardization](https://www.tensortonic.com/problems/zscore-standardization?utm_source=github&utm_medium=community&utm_campaign=solutions) | Standardize NumPy features to zero mean and unit variance with explicit handling for constant columns. |

View my verified ML profile: [TensorTonic profile](https://www.tensortonic.com/profile/aman_bhatia9327?utm_source=github&utm_medium=community&utm_campaign=solutions)
<!-- tensortonic:end -->
