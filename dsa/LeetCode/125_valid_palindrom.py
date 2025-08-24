class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        s = s.split()
        print(s)

so = Solution()
p = so.isPalindrome("A man, a plan, a canal: Panama")
print(p)