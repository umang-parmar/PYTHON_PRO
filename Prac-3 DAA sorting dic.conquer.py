Practical-3
Aim: Implementation and Time analysis of sorting algorithms using divide and conquer method.

3.1 Implementation and Time analysis of Merge sort and Quicksort using Divide and Conquer algorithm
Merge sort Code:
import time

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    sorted_list = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1

    sorted_list.extend(left[i:])
    sorted_list.extend(right[j:])
    return sorted_list
def calculate_time(arr):
    start = time.perf_counter()
    merge_sort(arr)
    end = time.perf_counter()
    return end - start

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements separated by space: ").split()))

best_case = sorted(arr)
average_case = arr.copy()
worst_case = sorted(arr, reverse=True)

print("\n--- MERGE SORT TIME ANALYSIS ---")
print("Best Case Time   :", calculate_time(best_case))
print("Average Case Time:", calculate_time(average_case))
print("Worst Case Time  :", calculate_time(worst_case))

Merge sort Output:







Quick sort Code:
import time

def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]
    left = []
    right = []

    for x in arr[1:]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)
    return quick_sort(left) + [pivot] + quick_sort(right)

def calculate_time(arr):
    start = time.perf_counter()
    quick_sort(arr)
    end = time.perf_counter()
    return end - start

n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements separated by space: ").split()))
best_case = sorted(arr)                 
average_case = arr.copy()              
worst_case = sorted(arr, reverse=True)  

print("\n--- QUICK SORT TIME ANALYSIS ---")
print("Best Case Time   :", calculate_time(best_case))
print("Average Case Time:", calculate_time(average_case))
print("Worst Case Time  :", calculate_time(worst_case))
Quick sort Output:






















3.2 Implementation and Time analysis of max-heap sort algorithm
Code:
def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and arr[left] > arr[largest]:
        largest = left

    if right < n and arr[right] > arr[largest]:
        largest = right

    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Extract elements
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)

arr = list(map(int, input("Enter elements separated by space: ").split()))
heap_sort(arr)

print("Sorted array:", arr)

Output:


