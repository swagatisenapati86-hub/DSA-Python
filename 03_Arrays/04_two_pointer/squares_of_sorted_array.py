# brute force
# squaring all and then sorting
def sortedSquare(nums):
    res = []
    for i in range(len(nums)):
        res.append(nums[i] * nums[i])
    res.sort()

    return res

nums = [-4, -1, 0, 3, 9 ,10]
print(sortedSquare(nums))

# optimal approach
def sortedSquare(nums):
    res = [0] * len(nums)

    for i in range (len(nums)):
        nums[i] = nums[i] * nums[i]

    left, right = 0, len(nums)-1

    for pos in range(len(nums)-1, -1, -1):
        if nums[left] > nums[right]:
            res[pos] = nums[left]
            left += 1  
        else:
            res[pos] = nums[right]
            right -= 1      
    return res
nums = [-4, -1, 0, 3, 9 ,10]
print(sortedSquare(nums))