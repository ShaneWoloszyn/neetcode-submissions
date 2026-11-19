class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        directionMap = {(i + 1):[] for i in range(n)}

        for source, target, time in times:
            directionMap[source].append([target, time])
        
        minHeap = [(0, k)]
        t = 0
        visited = set()
        # put our starting node in the minHeap
        
        while minHeap:
            time, target = heapq.heappop(minHeap)
            if target in visited:
                continue
            
            visited.add(target)
            t = time
            
            for nextTarget, nextTime in directionMap[target]:
                heapq.heappush(minHeap, (t + nextTime, nextTarget))
        
        return t if len(visited) == n else -1