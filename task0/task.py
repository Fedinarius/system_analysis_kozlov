import pandas as pd
import os

def main():
    df = pd.read_csv("task0/task2.csv", names=['A', 'B'])
    matrix = [[0] * 5 for _ in range(5)]
    for index, row in df.iterrows():
        matrix[row['A'] - 1][row['B'] - 1] = 1
        matrix[row['B'] - 1][row['A'] - 1] = 1
    return matrix


if __name__ == "__main__":
    main()
