class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        s = set(nums)
        for num in s:
            if nums.count(num)==1:
                return num
        