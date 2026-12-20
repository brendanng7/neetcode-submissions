class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        inBound = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for src, dest in prerequisites:
            inBound[dest] += 1
            adj[src].append(dest)
        
        queue = deque()
        for i, numInBound in enumerate(inBound):
            if numInBound == 0:
                queue.append(i)
        
        while queue:
            node = queue.popleft()
            for n in adj[node]:
                inBound[n] -= 1
                if inBound[n] == 0:
                    queue.append(n)
        
        return sum(inBound) == 0
