import random
from time import perf_counter

class PriorityQueueDNode:
    """
    هيكل بيانات كومة عظيمة (Max-Heap) متفرعة بـ d من الأبناء لكل عنصر.
    تمت إعادة كتابة المنطق بالكامل مع استبدال التكرار المباشر والتنظيم التراكبي.
    """
    def __init__(self, arity=2):
        if arity < 2:
            raise ValueError("درجة الكومة يجب أن تكون 2 أو أكثر")
        self._d = arity
        self._container = []

    def insert_element(self, element):
        # إضافة العنصر في نهاية القائمة ثم رفع العنصر للأعلى (Sift-up)
        self._container.append(element)
        curr_idx = len(self._container) - 1
        
        while curr_idx > 0:
            parent_idx = (curr_idx - 1) // self._d
            if self._container[parent_idx] >= element:
                break
            self._container[curr_idx] = self._container[parent_idx]
            curr_idx = parent_idx
            
        self._container[curr_idx] = element

    def extract_maximum(self):
        if not self._container:
            raise IndexError("لا يمكن السحب من كومة فارغة")
            
        top_val = self._container[0]
        last_val = self._container.pop()
        
        if self._container:
            idx = 0
            n_elements = len(self._container)
            
            while True:
                start_child = self._d * idx + 1
                if start_child >= n_elements:
                    break
                
                end_child = min(start_child + self._d, n_elements)
                
                # البحث عن أكبر ابن يدوياً بدون استخدام key في max
                highest_child_idx = start_child
                for c_idx in range(start_child + 1, end_child):
                    if self._container[c_idx] > self._container[highest_child_idx]:
                        highest_child_idx = c_idx
                
                if self._container[highest_child_idx] <= last_val:
                    break
                    
                self._container[idx] = self._container[highest_child_idx]
                idx = highest_child_idx
                
            self._container[idx] = last_val
            
        return top_val

    def is_empty(self):
        return len(self._container) == 0

def run_performance_test(arity_factor, dataset):
    pq = PriorityQueueDNode(arity=arity_factor)
    
    t_start = perf_counter()
    for item in dataset:
        pq.insert_element(item)
    push_duration = perf_counter() - t_start
    
    t_start = perf_counter()
    while not pq.is_empty():
        pq.extract_maximum()
    pop_duration = perf_counter() - t_start
    
    return push_duration, pop_duration

if __name__ == "__main__":
    random.seed(42)  # توحيد النتائج
    dataset_sample = [random.randint(1, 10000) for _ in range(20000)]
    
    for arity in [2, 3, 4, 8]:
        t_in, t_out = run_performance_test(arity, dataset_sample)
        print(f"Heap Branching ({arity}-ary) => Push Time: {t_in:.5f}s | Pop Time: {t_out:.5f}s")
