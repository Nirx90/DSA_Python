
class solution():
    def check(self,str):
        temp = str[::-1]
        if str == temp:
            return True
        return False

    def longestPalindrome(self,s):

        if len(s)>1000:
            return None
        subpal = []
        if len(s) == 1:
            return s[:1]
        flag = False
        for i in range(len(s)):
            for j in range(len(s)):
                if s[i] == s[j]:
                    flag = True
        if flag:
            for i in range(len(s)):
                for j in range(len(s),i+1,-1):
                    tempstr = s[i:j]
                    ch = self.check(tempstr)
                    if(ch == True):
                        subpal.append(tempstr)
        max = 0
        for i in range(len(subpal)-1):
            if len(subpal[max]) < len(subpal[i+1]):
                max = i+1
        print(subpal)
        if subpal:
            return subpal[max]
        return s[:1]

so = solution()
print(so.longestPalindrome())
# print(longestPalindrome("abcdefgiko")) 
# s = "ac"
# if len(s) < 2:
#     print(s[:1])
            