# The problem asks us to sort an array containing 0, 1, and 2 in-place.
"""
Algorithm: Dutch National Flag Algorithm
nums[mid] == 0 → swap low and mid; increment both.
nums[mid] == 1 → increment mid.
nums[mid] == 2 → swap mid and high; decrement high.

"""
def sortColors(nums):
    low = 0
    mid = 0
    high = len(nums) - 1

    while mid <= high:

        if nums[mid] == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1

        elif nums[mid] == 1:
            mid += 1

        else:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1  # as the element coming from the high position is not yet checked, we decrement high but keep mid unchanged. 
                       
    return nums

nums = [0,1,2,1,2,0,2]
print(sortColors(nums))