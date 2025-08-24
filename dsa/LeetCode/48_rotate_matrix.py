class Solution(object):
    def rotate(self, matrix):
        """
        :type matrix: List[List[int]]
        :rtype: None Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix[0])
        for i in range(n):
            b = i
            a=n-1

            for j in range(n):
                a-=1
                

        print(matrix) 

        for i in range(n):
            for j in range(n):
                print(matrix[i][j],end=" ")
            print()

        

so = Solution()
so.rotate([[1,2,3],[4,5,6],[7,8,9]])
