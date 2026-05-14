                                                         Practicle-8
AIM:Implement LCS problem using dynamic programming.
Code:
def lcs(X, Y):
    m = len(X)
    n = len(Y)

    # Create LCS length table (c)
    c = [[0] * (n + 1) for _ in range(m + 1)]

    # Create direction table (b)
    b = [[""] * (n + 1) for _ in range(m + 1)]

    # Fill tables
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                c[i][j] = c[i - 1][j - 1] + 1
                b[i][j] = "D"   # Diagonal
            elif c[i - 1][j] >= c[i][j - 1]:
                c[i][j] = c[i - 1][j]
                b[i][j] = "U"   # Up
            else:
                c[i][j] = c[i][j - 1]
                b[i][j] = "L"   # Left

    return c, b


# Function to print LCS
def print_lcs(b, X, i, j):
    if i == 0 or j == 0:
        return ""
    if b[i][j] == "D":
        return print_lcs(b, X, i - 1, j - 1) + X[i - 1]
    elif b[i][j] == "U":
        return print_lcs(b, X, i - 1, j)
    else:
        return print_lcs(b, X, i, j - 1)


# Main
X = "ABCBDAB"
Y = "BDCABA"

c, b = lcs(X, Y)

# Print LCS Length Table
print("LCS Length Table c:")
print("   ", "  ".join(Y))
for i in range(len(c)):
    if i == 0:
        print(" ", c[i])
    else:
        print(X[i - 1], c[i])

# Print Direction Table
print("\nTable b:")
print("   ", "  ".join(Y))
for i in range(1, len(b)):
    print(X[i - 1], b[i][1:])

# Print Result
lcs_string = print_lcs(b, X, len(X), len(Y))

print("\nLength of the Longest Common Subsequence :", len(lcs_string))
print("The Longest Common Subsequence is", lcs_string)
OUTPUT: 


