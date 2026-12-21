nums = [2, 5, 1, 3]

for i in range(1, len(nums)):
    nums[i] = nums[i] + nums[i - 1]

print(nums)