# brute force
def revString(s):
    temp = []
    for i in range(len(s) - 1, -1, -1):
        temp.append(s[i])
    for i in range(len(s)):
        s[i]=temp[i]
    return s


s = ["h", "e", "l", "l", "o"]
res = revString(s)
print(res)


# optimal approach using two pointer
def revString(s):
    l = 0
    r = len(s) - 1
    while l < r:
        s[l], s[r] = s[r], s[l]
        l += 1
        r -= 1

    return s

s = ["h", "e", "l", "l", "o"]
print(revString(s))
