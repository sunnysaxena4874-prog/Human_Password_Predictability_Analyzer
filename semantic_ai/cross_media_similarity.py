import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score

def cosine_matrix(x) -> np.ndarray:
    x = np.asarray(x, float)
    n = np.linalg.norm(x, axis=1, keepdims=True)
    if (n == 0).any():
        raise ValueError("Zero vector has no cosine similarity")
    x = x / n
    return x @ x.T

def cluster(x, k=3, seed=42) -> dict:
    if not 2 <= k < len(x):
        raise ValueError("Need 2 <= k < number of texts")
    labels = KMeans(k, n_init=10, random_state=seed).fit_predict(x)
    return {"labels": labels.tolist(), "silhouette": float(silhouette_score(x, labels)),
            "xy": PCA(2, random_state=seed).fit_transform(x).tolist()}
