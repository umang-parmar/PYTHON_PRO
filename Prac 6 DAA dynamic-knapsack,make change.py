	                            Practicle-6
6.1 Implementation of making a change problem using dynamic programming.
Code: 
def coin_change_table(coins, amount):
    n = len(coins)

    # DP table
    dp = [[0] * (amount + 1) for _ in range(n)]

    # First row (only coin 1 assumed)
    for j in range(amount + 1):
        dp[0][j] = j  # using coin 1

    # Fill table
    for i in range(1, n):
        for j in range(amount + 1):
            if coins[i] <= j:
                dp[i][j] = min(dp[i-1][j], 1 + dp[i][j - coins[i]])
            else:
                dp[i][j] = dp[i-1][j]

    # Print table
    print("Coin Change Table :\n")
    
    print("Amount: ", end="")
    for j in range(amount + 1):
        print(j, end="  ")
    print("\n" + "-" * 40)

    for i in range(n):
        print(f"d{i+1}={coins[i]}  ", end="")
        for j in range(amount + 1):
            print(dp[i][j], end="  ")
        print()

    # Minimum coins
    min_coins = dp[n-1][amount]
    print(f"\nNumber of Coins Required to pay an amount {amount} : {min_coins}\n")

    # Backtracking to find coins used
    res = []
    i = n - 1
    j = amount

    while j > 0 and i >= 0:
        if i == 0:
            res.append(coins[i])
            j -= coins[i]
        elif dp[i][j] == dp[i-1][j]:
            i -= 1
        else:
            res.append(coins[i])
            j -= coins[i]

    # Print coin usage
    print("coin_denomination    no_of_coin")
    print("-" * 35)

    from collections import Counter
    count = Counter(res)

    total_coins = 0
    for coin in sorted(count.keys(), reverse=True):
        print(f"{coin}                  {count[coin]}")
        total_coins += count[coin]

    print("-" * 35)
    print(f"{amount}                  {total_coins}")


# Example usage
coins = [1, 4, 6]
amount = 8

coin_change_table(coins, amount)


OUTPUT:

6.2 Implementation of knapsack problem using dynamic programming.
Code: 
def knapsack_table(weights, values, capacity):
    n = len(weights)

    # DP table
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Fill DP table
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i-1] <= w:
                dp[i][w] = max(
                    dp[i-1][w],
                    values[i-1] + dp[i-1][w - weights[i-1]]
                )
            else:
                dp[i][w] = dp[i-1][w]

    # Print table
    print("Value Table :\n")

    print("Weight limit: ", end="")
    for w in range(capacity + 1):
        print(f"{w:2}", end=" ")
    print("\n" + "-" * 50)

    for i in range(1, n + 1):
        print(f"w{i}={weights[i-1]}, v{i}={values[i-1]} | ", end="")
        for w in range(capacity + 1):
            print(f"{dp[i][w]:2}", end=" ")
        print()

    print("\nMaximum value =", dp[n][capacity])


# Example input (same as your image)
weights = [1, 2, 5, 6, 7]
values = [1, 6, 18, 22, 28]
capacity = 11

knapsack_table(weights, values, capacity)
OUTPUT:




