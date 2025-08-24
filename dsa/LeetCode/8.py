def myAtoi( s):
    # s = int(s)
    # s = list(s)
    s = s.split()
    print(s)
    for i in range(len(s)):
        if s[i].isdigit():
            return int(s[i])
        else:
            pass


print(myAtoi("-42"))