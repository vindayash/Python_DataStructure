# Find the maximum sum of any contiguous subarray.

def kadane(nums):
    current = nums[0]
    best = nums[0]

    for x in nums[1:]:
        current = max(x, current + x)
        best = max(best, current)

    return best


if __name__ == "__main__":
    nums_list = [-2,1,-3,4,-1,2,1,-5,4]
    print(kadane(nums_list))  # Output: 6