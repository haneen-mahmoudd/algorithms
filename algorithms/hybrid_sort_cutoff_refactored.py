import random
from time import perf_counter

def direct_insertion(arr):
    arr_copy = list(arr)
    n = len(arr_copy)
    for i in range(1, n):
        element = arr_copy[i]
        j = i - 1
        while j >= 0 and arr_copy[j] > element:
            arr_copy[j + 1] = arr_copy[j]
            j -= 1
        arr_copy[j + 1] = element
    return arr_copy

def combine_segments(part1, part2):
    result = []
    ptr1 = 0
    ptr2 = 0
    len1 = len(part1)
    len2 = len(part2)
    
    while ptr1 < len1 and ptr2 < len2:
        if part1[ptr1] <= part2[ptr2]:
            result.append(part1[ptr1])
            ptr1 += 1
        else:
            result.append(part2[ptr2])
            ptr2 += 1
            
    while ptr1 < len1:
        result.append(part1[ptr1])
        ptr1 += 1
        
    while ptr2 < len2:
        result.append(part2[ptr2])
        ptr2 += 1
        
    return result

def adaptive_hybrid_sort(sequence, threshold_size):
    if len(sequence) <= threshold_size:
        return direct_insertion(sequence)
        
    halfway = len(sequence) // 2
    left_part = adaptive_hybrid_sort(sequence[:halfway], threshold_size)
    right_part = adaptive_hybrid_sort(sequence[halfway:], threshold_size)
    
    return combine_segments(left_part, right_part)

if __name__ == "__main__":
    random.seed(10)
    dataset = [random.randint(0, 99999) for _ in range(5000)]
    
    for limit in (4, 8, 16, 24, 32, 48, 64):
        t_start = perf_counter()
        output_list = adaptive_hybrid_sort(dataset, limit)
        t_end = perf_counter() - t_start
        print(f"Cutoff {limit:2}: {t_end:.5f}s | valid={output_list == sorted(dataset)}")
