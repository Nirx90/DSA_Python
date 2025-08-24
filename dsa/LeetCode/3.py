def lengthOfLongestSubstring( s):
    
    s = list(s)
    temp = "";
    
    for i in range(len(s)):
        if s[i] in temp:
            pass
        else:
            temp += s[i]
    print(temp)
    print(len(temp))
    return len(temp)

lengthOfLongestSubstring("pwwkew")