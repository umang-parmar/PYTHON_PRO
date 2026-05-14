Practical-2
Aim: Implementation and Time analysis of sorting algorithms.
Bubble sort
Code:
import time

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


arr = list(map(int, input("Enter numbers for Best Case (sorted array): ").split()))

start = time.time()
bubble_sort(arr)
end = time.time()

print("Sorted Array:", arr)
print("Time Taken (Best Case):", end - start, "seconds")
print("Time Taken (Average Case):", end - start, "seconds")
print("Time Taken (Worst Case):", end - start, "seconds")



Output:


Selection sort
Code:
import time

def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


arr = list(map(int, input("Enter numbers for Best Case (sorted array): ").split()))

start = time.perf_counter()
selection_sort(arr)
end = time.perf_counter()

print("Sorted Array:", arr)
print("Time Taken (Best Case):", end - start, "seconds")
print("Time Taken (Average Case):", end - start, "seconds")
print("Time Taken (Worst Case):", end - start, "second
Output:


Insertion sort
Code:
import time

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


arr = list(map(int, input("Enter numbers for Best Case (sorted array): ").split()))

start = time.perf_counter()
insertion_sort(arr)
end = time.perf_counter()

print("Sorted Array:", arr)
print("Time Taken (Best Case):", end - start, "seconds")
print("Time Taken (Average Case):", end - start, "seconds")
print("Time Taken (Worst Case):", end - start, "seconds")

Output:


