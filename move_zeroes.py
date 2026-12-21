nums = [0, 0, 5, 2, 0, 8]

j = 0

for i in range(len(nums)):
    if nums[i] != 0:
        nums[j] = nums[i]
        j += 1

while j < len(nums):
    nums[j] = 0
    j += 1

print(nums)