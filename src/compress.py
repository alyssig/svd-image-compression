import numpy as np

# function to compress imge using first k SVD components
def rank_k_approx(A, k):
    U, s, Vt = np.linalg.svd(A, full_matrices=False)

    # rebuild approx. of og imge
    return U[:, :k] @ np.diag(s[:k]) @ Vt[:k, :]
