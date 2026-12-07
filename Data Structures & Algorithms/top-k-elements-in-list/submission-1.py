class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        newdict = {}
        for num in nums:
            newdict[num] = newdict.get(num, 0) + 1
        countlist = [[] for y in range(0, len(nums) + 1)]
        for n, c in newdict.items():
            countlist[c].append(n)
        result = []
        for i in range(len(nums), 0, -1):
            for x in countlist[i]:
                result.append(x)
                if len(result) == k:
                    return result