"""
from collections import Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counter = Counter(tasks)
        prohibited = []
        time = 0

        while counter:
            task = None

            # Find the most frequent task that is not prohibited
            for t in counter:
                if t not in prohibited:
                    if task is None or counter[t] > counter[task]:
                        task = t

            if task is not None:
                counter[task] -= 1

                if counter[task] == 0:
                    del counter[task]

                prohibited.append(task)

            else:
                prohibited.append(None)

            # Advance time and release the oldest cooldown
            time += 1

            if len(prohibited) > n:
                prohibited.pop(0)

        return time
"""

from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        counter = Counter(tasks)
        heap = [-v for v in counter.values()]
        heapq.heapify(heap)

        queue = deque()
        time = 0

        while heap or queue:
            time += 1

            if heap:
                count = heapq.heappop(heap) + 1

                if count < 0:
                    queue.append((count, time + n))

            if queue and queue[0][1] == time:
                count, _ = queue.popleft()
                heapq.heappush(heap, count)

        return time
