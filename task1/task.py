import pandas as pd
import numpy as np
import io

def main(s: str, e: str):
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
    
if __name__ == "__main__":
    s = "1,2\n1,3\n3,4\n3,5\n5,6\n6,7"
    e = "1"
    main(s,e)
