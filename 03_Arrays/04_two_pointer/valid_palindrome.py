# brute force method
# tc = O(n)
# sc = O(n)
def isPalindrome(s):
    new_str=""  # it will create a new string
    for ch in s:
        if ('a'<= ch <='z'or
            'A'<= ch <='Z'or
            '0'<= ch <='9'):

            if 'A' <= ch <= 'Z':
                ch = chr(ord(ch) + 32)
            new_str += ch

    rev = new_str[::-1]
    return new_str == rev

s = input("Enter a string:")
result = isPalindrome(s)
print(result)



# optimal approach
# tc = O(n)
# sc = O(1)
def isPalindrome(s):
    left = 0
    right = len(s) - 1

    while left < right:
        if not (('a' <= s[left] <= 'z') or
                ('A' <= s[left] <= 'Z') or
                ('0' <= s[left] <= '9')):
            left += 1

        elif not (('a' <= s[right] <= 'z') or
                  ('A' <= s[right] <= 'Z') or
                  ('0' <= s[right] <= '9')):
            right -= 1

        else:
            l = s[left]
            r = s[right]

            if 'A' <= l <= 'Z':
                l = chr(ord(l) + 32)

            if 'A' <= r <= 'Z':
                r = chr(ord(r) + 32)

            if l != r:
                return False

            left += 1
            right -= 1

    return True


s = input("enter a string:")
result = isPalindrome(s)
print(result)



# another method
# using python built-in string method
def isPalindrome(s):
    left = 0
    right = len(s) - 1
    while left<right:
        if not s[left].isalnum():
            left+=1
        elif not s[right].isalnum():
            right-=1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left+=1
            right-=1
    return True

s=input("Enter a string:")
result=isPalindrome(s)
print(result)