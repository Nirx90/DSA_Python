class Solution:
    def kthSmallestPrimeFraction(self, arr, k: int):
        nl = []
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                nl.append(arr[i]/arr[j])

        nl.sort()
        sm = nl[k-1]
        for i in range(len(arr)):
            for j in range(i+1,len(arr)):
                if arr[i]/arr[j] == sm:
                    print ([arr[i],arr[j]])
        print(nl)

        
so = Solution()
so.kthSmallestPrimeFraction([1,7],1)