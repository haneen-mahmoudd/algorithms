import random
from time import perf_counter
from concurrent.futures import ProcessPoolExecutor
import heapq

def sequential_merge_sort(elements):
    if len(elements) < 2:
        return list(elements)
    
    mid_point = len(elements) // 2
    left_side = sequential_merge_sort(elements[:mid_point])
    right_side = sequential_merge_sort(elements[mid_point:])
    
    merged_output = []
    idx_l = 0
    idx_r = 0
    l_len = len(left_side)
    r_len = len(right_side)
    
    while idx_l < l_len and idx_r < r_len:
        if left_side[idx_l] <= right_side[idx_r]:
            merged_output.append(left_side[idx_l])
            idx_l += 1
        else:
            merged_output.append(right_side[idx_r])
            idx_r += 1
            
    while idx_l < l_len:
        merged_output.append(left_side[idx_l])
        idx_l += 1
        
    while idx_r < r_len:
        merged_output.append(right_side[idx_r])
        idx_r += 1
        
    return merged_output

def distributed_parallel_sort(elements, worker_count=2):
    if worker_count < 1:
        raise ValueError("Worker count must be positive")
    if len(elements) < 2 or worker_count == 1:
        return sequential_merge_sort(elements)
        
    segment_size = (len(elements) + worker_count - 1) // worker_count
    data_chunks = [elements[i:i + segment_size] for i in range(0, len(elements), segment_size)]
    
    with ProcessPoolExecutor(max_workers=worker_count) as executor:
        processed_chunks = list(executor.map(sequential_merge_sort, data_chunks))
        
    return list(heapq.merge(*processed_chunks))

if __name__ == "__main__":
    random.seed(123)
    dataset_vals = [random.randint(0, 99999) for _ in range(50000)]
    for processes in (1, 2, 4):
        t_start = perf_counter()
        sorted_res = distributed_parallel_sort(dataset_vals, processes)
        t_duration = perf_counter() - t_start
        print(f"{processes} process(es): {t_duration:.3f}s | correct={sorted_res == sorted(dataset_vals)}")
