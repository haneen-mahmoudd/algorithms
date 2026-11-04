import heapq

def combine_multi_sorted_streams(input_arrays):
    priority_heap = []
    
    for stream_idx in range(len(input_arrays)):
        if len(input_arrays[stream_idx]) > 0:
            val = input_arrays[stream_idx][0]
            priority_heap.append((val, stream_idx, 0))
            
    heapq.heapify(priority_heap)
    flattened_result = []
    
    while len(priority_heap) > 0:
        current_val, s_idx, item_idx = heapq.heappop(priority_heap)
        flattened_result.append(current_val)
        
        next_item_idx = item_idx + 1
        if next_item_idx < len(input_arrays[s_idx]):
            next_val = input_arrays[s_idx][next_item_idx]
            heapq.heappush(priority_heap, (next_val, s_idx, next_item_idx))
            
    return flattened_result

if __name__ == "__main__":
    nested_lists = [[1, 4, 7], [2, 5, 8], [3, 6, 9], [0, 10]]
    print("Merged sequence:", combine_multi_sorted_streams(nested_lists))
