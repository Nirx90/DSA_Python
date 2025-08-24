class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        k = 0
        # for i in range(len(nums)):
        #     if nums[i] != val:
        #         nums[k] = nums[i]
        #         k+= 1

        for i in range(len(nums)):
            if nums[i] == val:
                k += 1

        k = len(nums) - k
        return k
    
so = Solution()
# p = so.removeElement([0,1,2,2,3,0,4,2],2)
# print(p)
n=7
for i in range(n):
    for space in range(i):
        print(" ",end=" ")

    for star in range(n,i,-1):
        print("*",end=" ")

    print()