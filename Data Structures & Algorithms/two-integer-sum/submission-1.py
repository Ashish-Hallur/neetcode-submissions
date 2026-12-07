class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        adict = {}
        for i, n in enumerate(nums):
            if (target - n) in adict:
                return sorted([i, adict[target - n]])
            adict[n] = i