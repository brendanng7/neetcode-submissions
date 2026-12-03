class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numOfIslands = 0

        def dfs(x, y):
            neighbours = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
            for i, j in neighbours:
                if i < 0 or i >= len(grid) or j < 0 or j >= len(grid[0]):
                    continue
                elif grid[i][j] == "1":
                    grid[i][j] = "0"
                    print(i, j)
                    dfs(i, j)

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "1":
                    grid[i][j] = "0"
                    dfs(i, j)
                    numOfIslands += 1
        return numOfIslands