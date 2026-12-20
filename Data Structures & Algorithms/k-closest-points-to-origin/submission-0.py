import _heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        h = [] 
        for point in points:
            dist = point[0]**2 + point[1]**2
            h.append([dist, point])
        
        heapq.heapify(h)
        res = []
        for i in range(k):
            dist, point = heapq.heappop(h)
            res.append(point)

        return res

        


        