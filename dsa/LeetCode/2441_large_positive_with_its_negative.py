class Solution(object):
    def findMaxK(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nl = []
        for i in range(len(nums)):
            if nums[i] < 0:
                nl.append(nums[i])

        max = 0
        for i in range(len(nl)):
            for j in range(len(nums)):
                if nl[i] == nums[j]*-1:
                    if nums[j] > max:
                        max = nums[j]
        if max == 0:
            return -1
        return max
        print(nl)


so = Solution()
p = so.findMaxK([-1,2,-3,3])
# p = so.findMaxK([-1,10,6,7,-7,1])
print(p)