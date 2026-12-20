import _heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        while len(stones) > 1:
            stone1, stone2 = heapq.heappop_max(stones), heapq.heappop_max(stones)

            if stone1 > stone2:
                stone2 = stone1 - stone2
                heapq.heappush_max(stones, stone2)

        if len(stones) == 1:
            return stones[0]
        else:
            return 0
        



        