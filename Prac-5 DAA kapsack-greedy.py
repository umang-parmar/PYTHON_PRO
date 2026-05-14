Practical-5
Aim: Implementation of a knapsack problem using greedy algorithm

Code:
class Item:
    def __init__(self, profit, weight):
        self.profit = profit
        self.weight = weight
        self.ratio = profit / weight

def greedy_fractional_knapsack(items, W):
    n = len(items)
    x = [0] * n
    weight = 0
    total_value = 0

    # Sort items by profit/weight ratio
    items_sorted = sorted(
        enumerate(items),
        key=lambda x: x[1].ratio,
        reverse=True
    )

    i = 0
    while weight < W and i < n:
        index, item = items_sorted[i]

        if weight + item.weight <= W:
            x[index] = 1
            weight += item.weight
            total_value += item.profit
        else:
            x[index] = (W - weight) / item.weight
            total_value += item.profit * x[index]
            weight = W

        i += 1

    return x, total_value, weight

if __name__ == "__main__":
    n = int(input("Enter number of items: "))
    items = []

    for i in range(n):
        profit = float(input(f"Enter value of item {i+1}: "))
        weight = float(input(f"Enter weight of item {i+1}: "))
        items.append(Item(profit, weight))

    W = float(input("Enter knapsack capacity: "))

    solution, value, used_weight = greedy_fractional_knapsack(items, W)                                       
    print("\nSolution : [", end=" ")
    for s in solution:
        print(s, end=" ")
    print("]")

    print("Value :", value)
    print("\nObjects in Solution :")
    print("Object_No  weight  value")
    print("---------------------------------------------------------------")

    for i in range(n):
        if solution[i] > 0:
            print(f"{i+1:<10} {items[i].weight:<7} {items[i].profit}")

    print("---------------------------------------------------------------")
    print(f"{used_weight:<10} {value}")


Output:


