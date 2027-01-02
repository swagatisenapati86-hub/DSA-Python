# The problem asks us to sort an array containing 0, and 1 in-place.
# 1. Brute Force(Using two iterations)

arr = [1, 0, 1, 1, 0, 0, 1]

count = 0

# First iteration: Count zeros
for i in range(len(arr)):
    if arr[i] == 0:
        count += 1

# Second iteration: Overwrite array
for i in range(len(arr)):
    if i < count:
        arr[i] = 0
    else:
        arr[i] = 1

print(arr)


# 2. Optimal(Two Pointer approach)

def sortTwoColors(nums):
    i = 0
    j = len(nums) - 1

    while i < j:
        if nums[i] == 0:
            i += 1
        else:
            nums[i], nums[j] = nums[j], nums[i]
            j -= 1

    return nums


nums = [0, 1, 1, 0, 0, 1, 1]

print("BEFORE:", nums)
sortTwoColors(nums)
print("AFTER:", nums)