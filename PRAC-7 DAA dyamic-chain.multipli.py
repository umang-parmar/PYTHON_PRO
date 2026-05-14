                                 Practicle-7
AIM:Implementation of chain matrix multiplication using dynamic programming.
Code: 
import sys

def matrix_chain_order(p):
    n = len(p) - 1  # number of matrices

    # m[i][j] = minimum cost of multiplying Ai...Aj
    m = [[0] * n for _ in range(n)]

    # s[i][j] = index of k at which optimal split occurs
    s = [[0] * n for _ in range(n)]

    # l = chain length
    for l in range(2, n + 1):
        for i in range(n - l + 1):
            j = i + l - 1
            m[i][j] = sys.maxsize

            for k in range(i, j):
                cost = (m[i][k] +
                        m[k + 1][j] +
                        p[i] * p[k + 1] * p[j + 1])

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s


# Function to print optimal parenthesization
def print_optimal_parens(s, i, j):
    if i == j:
        print(f"A{i+1}", end="")
    else:
        print("(", end="")
        print_optimal_parens(s, i, s[i][j])
        print_optimal_parens(s, s[i][j] + 1, j)
     print(")", end="")
# MAIN PROGRAM
# Example input: matrices A1(5x4), A2(4x6), A3(6x2), A4(2x7)
p = [5, 4, 6, 2, 7]

m, s = matrix_chain_order(p)

n = len(p) - 1

# Print Cost Table
print("Cost Table (m):")
for row in m:
    print(row)

# Print Split Table
print("\nSplit Table (s):")
for row in s:
    print(row)

# Print minimum cost
print("\nMinimum number of multiplications:", m[0][n-1])

# Print optimal parenthesization
print("Optimal Parenthesization:", end=" ")
print_optimal_parens(s, 0, n - 1)
print()
OUTPUT:


