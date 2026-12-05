import numpy as np

# function to compress imge using first k SVD components
def rank_k_approx(A, k):
    U, s, Vt = np.linalg.svd(A, full_matrices=False)

    # rebuild approx. of og imge
    return U[:, :k] @ np.diag(s[:k]) @ Vt[:k, :]

# calc. storage needed
def storage(m, n, k):
    return k * (m + n + 1)

# calc. compression ratio
def compression_ratio(m, n, k):
    return (m * n) / storage(m, n, k)

# calc. relative error
def rel_error(A, B):
    return np.linalg.norm(A - B) / np.linalg.norm(A)

# predict error using singular values
def predicted_error(s, k):
    return np.sqrt(np.sum(s[k:]**2) / np.sum(s**2))

# find smallest rank that meets error target
def k_for_error(s, target):
    for k in range(1, len(s) + 1):
        if predicted_error(s, k) <= target:
            return k
