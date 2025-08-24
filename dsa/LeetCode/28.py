def strStr(haystack, needle):
    """
    :type haystack: str
    :type needle: str
    :rtype: int
    """
    y = len(needle)
    z = []
    for i in range(len(haystack)-y+1):
        z.append(haystack[i:y])
        y+=1

    print(z)
    for i in range(len(z)):
        if z[i]==needle:
            return i
    return -1

print(strStr("sadbutsad","sad"))