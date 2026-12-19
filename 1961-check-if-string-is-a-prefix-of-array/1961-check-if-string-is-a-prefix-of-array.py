import numpy as np
from scipy.sparse import csc_matrix

def encode_one_hot(text: str) -> csc_matrix:
    """Encode a lowercase string as a sparse (26, len(text)) binary image."""
    length = len(text)
    rows = np.frombuffer(text.encode("ascii"), dtype=np.uint8) - 97
    cols = np.arange(length, dtype=np.int32)
    data = np.ones(length, dtype=np.int8)
    return csc_matrix((data, (rows, cols)), shape=(26, length))


def aligned_mi_metrics(
    S: csc_matrix, P: csc_matrix
) -> tuple[float, float, float]:
    """
    Compute (MI, NMI, H(S|P)) from the spatially aligned binary joint histogram
    of two (26, L) one-hot images, zero-padded to max width.
    """
    width = max(S.shape[1], P.shape[1])
    total_pixels = 26 * width

    # Count (1, 1) overlaps via elementwise sparse Hadamard product
    w_min = min(S.shape[1], P.shape[1])
    n11 = int(S[:, :w_min].multiply(P[:, :w_min]).sum())
    n10 = int(S.nnz) - n11
    n01 = int(P.nnz) - n11
    n00 = total_pixels - (n11 + n10 + n01)

    joint = np.array([[n00, n01], [n10, n11]], dtype=np.float64) / total_pixels
    p_s = joint.sum(axis=1, keepdims=True)
    p_p = joint.sum(axis=0, keepdims=True)

    def entropy(probs: np.ndarray) -> float:
        nz = probs[probs > 0]
        return float(-np.sum(nz * np.log2(nz)))

    h_s = entropy(p_s)
    h_p = entropy(p_p)
    h_sp = entropy(joint)

    mi = max(0.0, h_s + h_p - h_sp)
    nmi = (2.0 * mi / (h_s + h_p)) if (h_s + h_p) > 0 else 1.0
    h_s_given_p = max(0.0, h_sp - h_p)

    return mi, nmi, h_s_given_p

class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        n = len(s)
        S = encode_one_hot(s)
        W = encode_one_hot("".join(words))

        # Discrete candidate domain: cumulative word boundaries L_k
        boundaries = np.cumsum([len(w) for w in words])

        for L_k in boundaries:
            if L_k != n:
                # Strict support check: skip mismatched lengths
                # (In the general registration case, aligned_mi_metrics would
                # show NMI < 1.0 and H(S|P_k) > 0 due to unmatched zero-padded pixels.)
                if L_k > n:
                    break
                continue

            P_k = W[:, :L_k]
            _, nmi, h_s_given_p = aligned_mi_metrics(S, P_k)

            # Exact registration: zero residual uncertainty and maximal NMI
            if np.isclose(h_s_given_p, 0.0, atol=1e-12) and np.isclose(nmi, 1.0, atol=1e-12):
                return True

        return False