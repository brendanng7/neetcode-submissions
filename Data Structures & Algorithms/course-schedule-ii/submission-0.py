class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        inBound = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        for src, dest in prerequisites:
            inBound[dest] += 1
            adj[src].append(dest)

        res = []

        queue = deque()
        for i, numOfInBound in enumerate(inBound):
            if numOfInBound == 0:
                queue.append(i)
                res.append(i)
        
        while queue:
            node = queue.popleft()
            for n in adj[node]:
                inBound[n] -= 1
                if inBound[n] == 0:
                    queue.append(n)
                    res.append(n)
        
        res.reverse()
        return res if sum(inBound) == 0 else []
                