class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        nList = []
        for i in range(len(nums)):
            sum=0
            temp = []
            k=i
            while(len(temp)<3):
                sum += nums[k]
                if sum<=0:
                    temp.append(nums[k])

        print(nList)


so =Solution()
# so.threeSum([-1,0,1,2,-1,-4])

print(255%16)