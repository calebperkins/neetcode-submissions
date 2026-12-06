from collections import Counter, deque
import heapq


def min_cycles(tasks: list[str], n: int) -> int:
    counts = Counter(tasks)
    time = 0

    # a max queue of the most frequent tasks that are ready
    ready = [(count, task) for task, count in counts.items()]
    heapq.heapify_max(ready)

    # pending tasks - (when ready, remaining, task ID)
    waiting: deque[tuple[int, int, str]] = deque()

    while ready or waiting:
        # move ready tasks back to PQ
        while waiting and time >= waiting[0][0]:
            _, count, task_id = waiting.popleft()
            heapq.heappush_max(ready, (count, task_id))

        if ready:
            count, task_id = heapq.heappop_max(ready)
            time += 1

            if count > 1:
                waiting.append((time + n, count - 1, task_id))
        else:
            time = waiting[0][0]  # idle

    return time


class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        return min_cycles(tasks, n)
