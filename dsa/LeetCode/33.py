def search(nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: int
    """
    if target == 0:
        for i in range(len(nums)):
            if nums[i] == target:
                return i
            
    n1 = nums[:target]
    n2 = nums[target:]
    n3 = n2+n1

    print(n1)
    print(n2)
    print(n3)
    for i in range(len(n3)):
        if n3[i] == target:
            return i
    return -1



print(search([1,3],1))