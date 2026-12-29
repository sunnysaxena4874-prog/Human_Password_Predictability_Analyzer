# Algorithms
- Shannon entropy: H(X) = -sum p log2 p, per character.
- Conditional entropy: H(X|Y) = H(X,Y) - H(Y).
- Mutual information: H(X)+H(Y)-H(X,Y); conditional MI is its average over strata.
- Permutation test: shuffle one variable, p = (hits+1)/(runs+1).
- Holm: sorted p-values times m, m-1, ...; kept non-decreasing.
- Bootstrap: resample with replacement, take the 2.5 and 97.5 percentiles.
- Cosine similarity: A.B / (|A||B|). Clustering: k-means; PCA only for plotting.
- Logistic regression: odds ratio = exp(coefficient).
- ECE: size-weighted gap between predicted and observed rates per bin.
