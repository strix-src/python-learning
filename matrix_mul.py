def matmul(A, B):
    if len(A[0]) != len(B):
        raise ValueError(
            f"Dimension mismatch: A has {len(A[0])} columns but B has {len(B)} rows"
        )

    n = len(A)
    p = len(B[0])
    m = len(B)

    C = [[0] * p for _ in range(n)]
    for i in range(n):
        for j in range(p):
            s = 0
            for k in range(m):
                s += A[i][k] * B[k][j]
            C[i][j] = s
    return C


if __name__ == "__main__":
    A = [[1, 2], [3, 4]]
    B = [[5, 6], [7, 8]]
    print(matmul(A, B))
