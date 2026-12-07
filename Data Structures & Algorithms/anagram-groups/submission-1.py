class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # newlist = []
        # for i in strs:
        #     newnewlist = []
        #     for j in strs:
        #         if sorted(i) == sorted(j):
        #             newnewlist.append(j)
        #             strs.remove(j)
        #     newlist.append(newnewlist)
        # return newlist
        newlist = []
        for i in strs:
            newlist.append(sorted(i))
        newdict = {}
        for i, n in enumerate(newlist):
            newdict.setdefault("".join(n),[]).append(strs[i])
        return list(newdict.values())