import heapq

CLIENT_ARRIVAL_LIST = [(1, "Customer A"), (2, "Customer B"), (3, "Customer C"), (5, "Customer D")]

def execute_queue_simulation(client_requests, num_service_counters=2, processing_time=3):
    if num_service_counters < 1 or processing_time < 0:
        raise ValueError("Invalid configuration parameters")
    
    counter_free_times = [0] * num_service_counters
    pending_events = []
    
    seq_id = 0
    for arrival_time, client_name in client_requests:
        heapq.heappush(pending_events, (arrival_time, seq_id, client_name))
        seq_id += 1
        
    execution_log = []
    
    while len(pending_events) > 0:
        a_time, _, client_id = heapq.heappop(pending_events)
        
        selected_counter = 0
        earliest_time = counter_free_times[0]
        for idx in range(1, num_service_counters):
            if counter_free_times[idx] < earliest_time:
                earliest_time = counter_free_times[idx]
                selected_counter = idx
                
        service_start = a_time if a_time > counter_free_times[selected_counter] else counter_free_times[selected_counter]
        service_end = service_start + processing_time
        counter_free_times[selected_counter] = service_end
        
        execution_log.append((client_id, a_time, selected_counter + 1, service_start, service_end))
        
    return execution_log

if __name__ == "__main__":
    simulation_results = execute_queue_simulation(CLIENT_ARRIVAL_LIST)
    for c_id, a_t, counter_num, s_t, e_t in simulation_results:
        print(f"{c_id}: arrives {a_t}, teller {counter_num}, starts {s_t}, finishes {e_t}")
