class Solution(object):
    def minFallingPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        ref = 1
        for i in range(len(grid)):
            for j in range(len(grid)):
                for k in range(len(grid)):
                    if(i==j and ref%2==0):
                        pass
                    else:
                        grid[i][j]


