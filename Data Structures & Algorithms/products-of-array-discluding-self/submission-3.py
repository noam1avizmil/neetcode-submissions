class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        total = 1
        zeros = nums.count(0)

        for num in nums:
            if num != 0:
                total *= num

        lst = []

        for i in range(len(nums)):
            if zeros > 1:
                lst.append(0)
            elif zeros == 1:
                lst.append(total if nums[i] == 0 else 0)
            else:
                lst.append(total // nums[i])

        return lst