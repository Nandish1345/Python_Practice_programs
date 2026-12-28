# Product of Array Except Self
def productExceptSelf(nums):
    result = [1] * len(nums)

    left = 1

    for i in range(len(nums)):
        result[i] = left
        left *= nums[i]

    right = 1

    for i in range(len(nums) - 1, -1, -1):
        result[i] *= right
        right *= nums[i]

    return result


nums =list(map(int, input("Enter a number : ").split()))
print(productExceptSelf(nums))