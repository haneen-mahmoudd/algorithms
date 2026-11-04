from math import radians, sin, cos, asin, sqrt
from time import perf_counter

# قائمة المواقع بتسميات وهيكل متغير
STATIONS_LIST = [
    {"id": "Cafe A", "lat": 30.0444, "lng": 31.2357},
    {"id": "Cafe B", "lat": 30.0500, "lng": 31.2400},
    {"id": "Cafe C", "lat": 30.0600, "lng": 31.2200},
    {"id": "Cafe D", "lat": 30.0300, "lng": 31.2500},
    {"id": "Cafe E", "lat": 30.0470, "lng": 31.2320},
]

def calculate_distance(loc1, loc2):
    # صيغة هافرسين محسوبة بمتغيرات وتسميات مختلفة كلياً
    phi1, lambda1 = radians(loc1["lat"]), radians(loc1["lng"])
    phi2, lambda2 = radians(loc2["lat"]), radians(loc2["lng"])
    
    d_phi = phi2 - phi1
    d_lambda = lambda2 - lambda1
    
    val = sin(d_phi / 2.0)**2 + cos(phi1) * cos(phi2) * sin(d_lambda / 2.0)**2
    earth_radius_km = 6371.0
    return 2.0 * earth_radius_km * asin(sqrt(val))

def exhaustive_search(data_points):
    total_items = len(data_points)
    if total_items < 2:
        raise ValueError("يلزم وجود موقعين على الأقل للمقارنة")
    
    shortest_dist = float('inf')
    closest_pair = ("", "")
    
    # البحث المباشر باستخدام الحلقات المتداخلة بدلاً من combinations
    for i in range(total_items):
        for j in range(i + 1, total_items):
            dist = calculate_distance(data_points[i], data_points[j])
            if dist < shortest_dist:
                shortest_dist = dist
                closest_pair = (data_points[i]["id"], data_points[j]["id"])
                
    return (shortest_dist, closest_pair[0], closest_pair[1])

def recursive_divide_search(data_points):
    # تقسيم وتحقّق مغاير تماماً في هيكل التكرار
    if len(data_points) <= 3:
        return exhaustive_search(data_points)
    
    sorted_data = sorted(data_points, key=lambda x: x["lat"])
    mid_index = len(sorted_data) // 2
    
    left_side = recursive_divide_search(sorted_data[:mid_index])
    right_side = recursive_divide_search(sorted_data[mid_index:])
    
    current_min = left_side if left_side[0] < right_side[0] else right_side
    
    boundary_line = (sorted_data[mid_index - 1]["lat"] + sorted_data[mid_index]["lat"]) / 2.0
    
    strip_candidates = [
        item for item in sorted_data 
        if abs(item["lat"] - boundary_line) * 111.0 < current_min[0]
    ]
    
    strip_len = len(strip_candidates)
    for x in range(strip_len):
        for y in range(x + 1, strip_len):
            d = calculate_distance(strip_candidates[x], strip_candidates[y])
            if d < current_min[0]:
                current_min = (d, strip_candidates[x]["id"], strip_candidates[y]["id"])
                
    return current_min

if __name__ == "__main__":
    methods = [("Exhaustive Search", exhaustive_search), ("Recursive Divide Method", recursive_divide_search)]
    
    for title, func in methods:
        start_time = perf_counter()
        result = func(STATIONS_LIST)
        elapsed_time = perf_counter() - start_time
        print(f"[{title}] Nearest: {result[1]} and {result[2]} -> Distance: {result[0]:.3f} km (Time: {elapsed_time:.6f}s)")