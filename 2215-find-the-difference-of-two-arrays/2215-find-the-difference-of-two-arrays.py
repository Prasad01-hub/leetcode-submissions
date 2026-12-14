class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        
        s1 = set(nums1)
        s2 = set(nums2)
        return [sorted(s1-s2),sorted(s2-s1)]