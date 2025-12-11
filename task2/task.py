import pandas as pd
import numpy as np
import io

def calc_relations(s):
    df = pd.read_csv(io.StringIO(s), header=None, names=["A", "B"])
    n = int(max(df[['A', 'B']].max()))

    matrix_r1 = np.zeros((n,n), dtype=int)

    for _, row in df.iterrows():
        matrix_r1[row['A'] - 1][row['B'] - 1] = 1

    matrix_r2 = matrix_r1.T.copy()

    matrix_r3 = np.zeros((n,n), dtype=bool)
    for i in range(2, n):
        pk = np.linalg.matrix_power(matrix_r1, i)
        matrix_r3 |= (pk > 0)

    matrix_r4 = matrix_r3.T.copy()

    S = (matrix_r2 @ matrix_r2.T) > 0        
    np.fill_diagonal(S, 0)               
    matrix_r5 = S
    
    ans = (matrix_r1.astype(bool).tolist(), matrix_r2.astype(bool).tolist(), matrix_r3.astype(bool).tolist(), matrix_r4.astype(bool).tolist(), matrix_r5.astype(bool).tolist())
    return ans


def task(s: str, root_id: int):
    df = pd.read_csv(io.StringIO(s), header=None, names=["A", "B"])
    n = int(max(df[['A', 'B']].max()))
    count_rel = 5
    m = np.zeros((n,count_rel), dtype=int)

    test = calc_relations(s)

    # расчет количества исходящих связей
    for k, mat in enumerate(test):
        for i in range(len(mat)):
            for j in range(len(mat)):
                if mat[i][j]:
                    m[i][k] += 1
        
    
    P = np.zeros(count_rel, dtype=float)
    H = np.zeros(n, dtype=float)
    for i in range(n):
        for j in range(count_rel):
            P[j] = m[i][j] / (n - 1)
            if P[j] != 0:
                H[i] += (-1 * (P[j] * np.log2(P[j])))
            
    layers = 5
    coef = 1 / (np.e * np.log(2))
    ref_entropy = coef * layers * n
    entropy = sum(H)
    print(entropy)
    comp = entropy / ref_entropy
    return round(float(entropy), 1), round(float(comp), 1)



