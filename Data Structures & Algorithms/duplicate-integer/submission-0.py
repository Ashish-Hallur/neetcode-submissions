class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        theset = set(nums)
        return len(theset)<len(nums)