                                PRACTICLE-10
AIM:Implementation of String Matching algorithms
10.1Naive string matching
Code:
def naive_string_match(text, pattern):
    n = len(text)
    m = len(pattern)

    print("Pattern found at positions:")

    # Loop through the text
    for i in range(n - m + 1):
        match = True

        # Check for pattern match
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break

        # If pattern matches
        if match:
            print(i)

# Example usage
text = "AABAACAADAABAABA"
pattern = "AABA"

naive_string_match(text, pattern)
OUTPUT:

10.2 Rabin Karp algorithm.
Code:
def rabin_karp(text, pattern, d=256, q=101):
    n = len(text)
    m = len(pattern)
    p_hash = 0  # hash value for pattern
    t_hash = 0  # hash value for text window
    h = 1

    # Calculate h = pow(d, m-1) % q
    for i in range(m - 1):
        h = (h * d) % q

    # Calculate initial hash values
    for i in range(m):
        p_hash = (d * p_hash + ord(pattern[i])) % q
        t_hash = (d * t_hash + ord(text[i])) % q

    print("Pattern found at positions:")

    # Slide the pattern over text
    for i in range(n - m + 1):

        # Check hash values
        if p_hash == t_hash:
            match = True

            # Verify characters one by one
            for j in range(m):
                if text[i + j] != pattern[j]:
                    match = False
                    break

            if match:
                print(i)

        # Calculate hash for next window
        if i < n - m:
            t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q

            # Convert negative hash to positive
            if t_hash < 0:
                t_hash += q

# Example usage
text = "AABAACAADAABAABA"
pattern = "AABA"

rabin_karp(text, pattern)
OUTPUT:




