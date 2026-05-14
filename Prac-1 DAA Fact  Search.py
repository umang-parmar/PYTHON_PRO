Practical-1
Aim: Implementation of Factorial and searching methods
1.1 Implementation and Time analysis of factorial program using iterative and recursive method               

Code: (Using Iterative Method)
import time

def factorial(n):
    if n < 0:
        return ValueError("Factorial is not defined for negative numbers")

    result = 1
    iterations = 0  
    for i in range(1, n + 1):
        result *= i
        iterations += 1  

    return result, iterations

n = int(input("Enter a number to find factorial: "))

start = time.perf_counter()
fact, iterations = factorial(n)
end = time.perf_counter()

print("Factorial of", n, "is:", fact)
print("Number of iterations:", iterations)

print("Time Taken (Best Case):", end - start, "seconds")
print("Time Taken (Average Case):", end - start, "seconds")
print("Time Taken (Worst Case):", end - start, "seconds")

Output:


Code: (Using Recursive Method)
import time

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

def factorial_with_count(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1, 1
    result, count = factorial_with_count(n - 1)
    return n * result, count + 1

# User input
try:
    n = int(input("Enter a non-negative integer: "))
    if n < 0:
        raise ValueError("Negative number entered")
except ValueError as e:
    print("Invalid input:", e)
    exit()
start_time = time.perf_counter()
fact, calls = factorial_with_count(n)
end_time = time.perf_counter()

print("Factorial of", n, "is:", fact)
print("Number of recursive calls:", calls)
print("Time taken:", end_time - start_time, "seconds")


Output:














Aim: 1.2 Implementation and Time analysis of linear and binary search algorithm

Code: (Linear Search)
import time

def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

arr = [10, 25, 30, 45, 50]
key = 30

start = time.perf_counter()
result = linear_search(arr, key)
end = time.perf_counter()

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")

print("Sorted Array:", arr)  # (Just for format consistency)

print("Time Taken (Best Case):", end - start, "seconds")
print("Time Taken (Average Case):", end - start, "seconds")
print("Time Taken (Worst Case):", end - start, "seconds")




Output:


Code: (Binary Search)
import time

def binary_search(arr, key):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == key:
            return mid
        elif key < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1

arr = [10, 20, 30, 40, 50]
key = 30

start = time.perf_counter()
result = binary_search(arr, key)
end = time.perf_counter()

if result != -1:
    print("Element found at index", result)
else:
    print("Element not found")

print("Sorted Array:", arr)

print("Time Taken (Best Case):", end - start, "seconds")
print("Time Taken (Average Case):", end - start, "seconds")
print("Time Taken (Worst Case):", end - start, "seconds")



Output:


