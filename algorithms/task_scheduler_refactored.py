import heapq
from itertools import count

class PriorityTaskQueue:
    def __init__(self):
        self._heap_data = []
        self._sequence_gen = count()

    def append_task(self, task_name, task_priority):
        heapq.heappush(self._heap_data, (-int(task_priority), next(self._sequence_gen), task_name))

    def pop_highest_priority(self):
        if not self._heap_data:
            return None
        neg_priority, _, task_name = heapq.heappop(self._heap_data)
        return task_name, -neg_priority

    def count_tasks(self):
        return len(self._heap_data)

def main():
    scheduler_instance = PriorityTaskQueue()
    print("Commands: INSERT, EXTRACT-MAX, EXIT")
    while True:
        cmd = input("> ").strip().upper()
        if cmd == "INSERT":
            name = input("Task title: ").strip()
            try:
                prio = int(input("Priority: "))
            except ValueError:
                print("Priority must be an integer.")
                continue
            scheduler_instance.append_task(name, prio)
            print("Task added.")
        elif cmd == "EXTRACT-MAX":
            res = scheduler_instance.pop_highest_priority()
            if res:
                print(f"Executing: {res[0]} (priority {res[1]})")
            else:
                print("No pending tasks.")
        elif cmd == "EXIT":
            break
        else:
            print("Unknown command.")

if __name__ == "__main__":
    main()
