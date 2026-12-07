class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        newdict = {}
        for num in nums:
            newdict[num] = newdict.get(num, 0) + 1
        sortdict = dict(sorted(newdict.items(), key = lambda x: x[1], reverse = True))
        newlist = []
        allkeys = list(sortdict.keys())
        for i in range(k):
            newlist.append(allkeys[i])
        return newlist