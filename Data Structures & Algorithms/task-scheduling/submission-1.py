import heapq
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = list(count.values())
        heapq.heapify_max(maxHeap)

        time = 0
        queue = deque()

        while maxHeap or queue:
            time += 1
            if maxHeap:
                cur = heapq.heappop_max(maxHeap) - 1
                if cur:
                    queue.append([cur, time + n])
                
            if queue and queue[0][1] == time:
                heapq.heappush_max(maxHeap, queue.popleft()[0])
        
        return time
                
        
