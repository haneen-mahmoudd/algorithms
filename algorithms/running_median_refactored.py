import heapq

class StreamMedianTracker:
    def __init__(self):
        self.min_heap = []
        self.max_heap = []

    def insert_number(self, val):
        if not self.max_heap or val <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -val)
        else:
            heapq.heappush(self.min_heap, val)
            
        max_len = len(self.max_heap)
        min_len = len(self.min_heap)
        
        if max_len > min_len + 1:
            shifted = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, shifted)
        elif min_len > max_len:
            shifted = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -shifted)
            
        return self.get_current_median()

    def get_current_median(self):
        if len(self.max_heap) == 0:
            raise ValueError("Empty tracker")
            
        m_len = len(self.max_heap)
        u_len = len(self.min_heap)
        
        if m_len > u_len:
            return float(-self.max_heap[0])
        else:
            return (-self.max_heap[0] + self.min_heap[0]) / 2.0

if __name__ == "__main__":
    tracker_obj = StreamMedianTracker()
    user_input = input("Enter numbers separated by spaces: ").strip()
    for token_str in user_input.split():
        current_median = tracker_obj.insert_number(float(token_str))
        print(f"After {token_str}: median = {current_median}")
