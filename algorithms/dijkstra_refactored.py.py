import heapq

GRAPH_NODES = {
    "A": {"B": 4, "C": 2},
    "B": {"A": 4, "C": 1, "D": 5},
    "C": {"A": 2, "B": 1, "D": 8},
    "D": {"B": 5, "C": 8}
}

def compute_min_cost(graph_data, origin):
    if origin not in graph_data:
        raise KeyError(f"Node missing: {origin}")
    
    costs = {}
    ancestors = {}
    for k in graph_data:
        costs[k] = float("inf")
        ancestors[k] = None
        
    costs[origin] = 0
    priority_list = []
    heapq.heappush(priority_list, (0, origin))
    
    while len(priority_list) > 0:
        current_weight, current_node = heapq.heappop(priority_list)
        
        if current_weight > costs[current_node]:
            continue
            
        for adjacent, edge_cost in graph_data[current_node].items():
            if edge_cost < 0:
                raise ValueError("Negative weight error")
                
            new_cost = current_weight + edge_cost
            if new_cost < costs[adjacent]:
                costs[adjacent] = new_cost
                ancestors[adjacent] = current_node
                heapq.heappush(priority_list, (new_cost, adjacent))
                
    return costs, ancestors

def construct_route(ancestors, destination):
    path_nodes = []
    curr = destination
    while curr is not None:
        path_nodes.insert(0, curr)
        curr = ancestors[curr]
    return path_nodes

if __name__ == "__main__":
    costs_dict, parents_dict = compute_min_cost(GRAPH_NODES, "A")
    for target_node in costs_dict:
        total_val = costs_dict[target_node]
        full_route = construct_route(parents_dict, target_node)
        print(f"A -> {target_node}: {total_val}; path: {' -> '.join(full_route)}")