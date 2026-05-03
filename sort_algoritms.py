import timeit
import random


def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i-1
        while j >=0 and key < lst[j] :
                lst[j+1] = lst[j]
                j -= 1
        lst[j+1] = key 
    return lst


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))


def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    # Спочатку об'єднайте менші елементи
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged


def get_test_data(size):
    random_list = [random.randint(0, size) for _ in range(size)]
    sorted_list = sorted(random_list)
    reversed_list = sorted_list[::-1]
    return random_list, sorted_list, reversed_list


def run_benchmarks(size):
    random_data, sorted_data, reversed_data = get_test_data(size)
    datasets = [
        ("Random", random_data),
        ("Sorted", sorted_data),
        ("Reversed", reversed_data)
    ]
    
    results = []
    
    for name, data in datasets:
        t_insertion = timeit.timeit(lambda: insertion_sort(data.copy()), number=5)
        t_merge = timeit.timeit(lambda: merge_sort(data.copy()), number=5)
        t_timsort = timeit.timeit(lambda: sorted(data.copy()), number=5)
        
        results.append((name, t_insertion, t_merge, t_timsort))
    
    return results


test_results = run_benchmarks(500)

print(f"{'Data Type':<12} | {'Insertion':<12} | {'Merge':<12} | {'Timsort':<12}")
print("-" * 55)
for name, ins, mer, tim in test_results:
    print(f"{name:<12} | {ins:<12.5f} | {mer:<12.5f} | {tim:<12.5f}")

