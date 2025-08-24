def twoSum(nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: List[int]
    """
    mid = len(nums)//2

    
    for i in range(mid):
        if nums[i] + nums[mid] == target:
            return[i,mid]  
    if target < nums[0] + nums[mid]:
        twoSum(nums[k:mid])
    elif target < nums[k] + nums[mid]:
        twoSum(nums[mid:])
    if nums[k] + nums[mid] == target:
        print([k,mid])
        return [k,mid]
    if target < nums[k] + nums[mid]:
        twoSum(nums[k:mid])
    elif target < nums[k] + nums[mid]:
        twoSum(nums[mid:])

twoSum([1,2,7,11,15],9)