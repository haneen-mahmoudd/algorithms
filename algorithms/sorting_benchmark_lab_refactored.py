import random
from time import perf_counter

def execute_insertion_sort(arr_data):
    arr = list(arr_data)
    for idx in range(1, len(arr)):
        key = arr[idx]
        pos = idx - 1
        while pos >= 0 and arr[pos] > key:
            arr[pos + 1] = arr[pos]
            pos -= 1
        arr[pos + 1] = key
    return arr

def execute_merge_sort(arr_data):
    length = len(arr_data)
    if length < 2:
        return list(arr_data)
    
    mid = length // 2
    left_sub = execute_merge_sort(arr_data[:mid])
    right_sub = execute_merge_sort(arr_data[mid:])
    
    merged_list = []
    i = 0
    j = 0
    while i < len(left_sub) and j < len(right_sub):
        if left_sub[i] <= right_sub[j]:
            merged_list.append(left_sub[i])
            i += 1
        else:
            merged_list.append(right_sub[j])
            j += 1
            
    while i < len(left_sub):
        merged_list.append(left_sub[i])
        i += 1
        
    while j < len(right_sub):
        merged_list.append(right_sub[j])
        j += 1
        
    return merged_list

def execute_quick_sort(arr_data):
    if len(arr_data) < 2:
        return list(arr_data)
    
    pivot_val = arr_data[len(arr_data) // 2]
    smaller_elements = []
    equal_elements = []
    larger_elements = []
    
    for x in arr_data:
        if x < pivot_val:
            smaller_elements.append(x)
        elif x == pivot_val:
            equal_elements.append(x)
        else:
            larger_elements.append(x)
            
    return execute_quick_sort(smaller_elements) + equal_elements + execute_quick_sort(larger_elements)

def run_sorting_evaluations():
    algorithm_map = {
        "Insertion": execute_insertion_sort,
        "Merge": execute_merge_sort,
        "Quick": execute_quick_sort,
        "Built-in": sorted
    }
    
    for test_size in (500, 1500, 3000, 6000):
        raw_items = list(range(test_size))
        random.shuffle(raw_items)
        print(f"\nElements: {test_size}")
        
        for name, algo_func in algorithm_map.items():
            start_t = perf_counter()
            sorted_res = algo_func(raw_items)
            dur = perf_counter() - start_t
            assert sorted_res == sorted(raw_items)
            print(f"{name:10} {dur:.6f}s")

if __name__ == "__main__":
    run_sorting_evaluations()
