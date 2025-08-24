class Solution(object):
    def letterCombinations(self, digits):
        """
        :type digits: str
        :rtype: List[str]
        """
        list1 = [[],[],["a","b","c"],["d","e","f"],["g","h","i"],["j","k","l"],["m","n","o"]]

        x = list(digits)
        for i in range(len(x)):
            x[i] = int(x[i])

        if len(x)==1:
            return list1[x[0]]
        
        if len(x) == 0:
            return x
        
        print(x)
        temp = []
        for a in range(len(x)):
            for i in range(len(list1[x[0]])):
                k = x[0]
                m = x[1]

                for j in range(3):
                    strc = ""
                    strc += list1[x[a]][i]+list1[x[a]+1][j]
                temp.append(strc)

        return temp
                

        
so = Solution()
print(so.letterCombinations("23"))
