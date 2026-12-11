class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}
        unique = []

        for num in nums:
            if num not in seen:
                seen[num] = 1
                unique.append(num)

        if len(unique) != len(nums):
            return True
        else:
            return False
            