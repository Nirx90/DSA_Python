class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        s = list(s)
        flag = True
        print(s)
        for i in range(0,len(s)-1,2):
            if s[i] == s[i+1]:
                print(s[i],s[i+1])
                flag = True
            else:
                flag = False

        return flag
    
so = Solution()
p = so.isValid("(){}")
print(p)