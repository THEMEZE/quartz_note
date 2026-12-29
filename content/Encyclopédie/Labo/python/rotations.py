"""Rodrigues, orthogonalité, quaternions, non-commutativité."""
import numpy as np
from scipy.linalg import expm
from scipy.spatial.transform import Rotation

def hat(n):
    a, b, c = n
    return np.array([[0, -c, b], [c, 0, -a], [-b, a, 0]], float)

def rodrigues(n, t):
    n = np.asarray(n, float) / np.linalg.norm(n)
    K = hat(n)
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * K @ K

if __name__ == "__main__":
    n, t = np.array([3, 4, 10]) / np.sqrt(125), 0.7
    R = rodrigues(n, t)
    assert np.allclose(R.T @ R, np.eye(3)) and np.isclose(np.linalg.det(R), 1)
    assert np.allclose(R, expm(t * hat(n)))
    assert np.allclose(R, Rotation.from_rotvec(t * n).as_matrix())
    assert np.isclose(np.trace(R), 1 + 2 * np.cos(t))
    A, B = rodrigues([1, 0, 0], np.pi / 2), rodrigues([0, 0, 1], np.pi / 2)
    print("R_x R_z = R_z R_x ?", np.allclose(A @ B, B @ A))
    print("OK")
