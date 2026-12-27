class Solution:
    def findMissingAndRepeatedValues(self, grid):
        ans = []
        s = set()

        n = len(grid)
        actualSum = 0

        for i in range(n):
            for j in range(n):
                actualSum += grid[i][j]

                if grid[i][j] in s:
                    a = grid[i][j]
                    ans.append(a)

                s.add(grid[i][j])

        expSum = (n * n) * (n * n + 1) // 2

        b = expSum + a - actualSum
        ans.append(b)

        return ans