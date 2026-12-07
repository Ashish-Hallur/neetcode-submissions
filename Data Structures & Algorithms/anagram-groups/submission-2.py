class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # newlist = []
        # for i in strs:
        #     newlist.append(sorted(i))
        newdict = {}
        # for i, n in enumerate(newlist):
        #     newdict.setdefault("".join(n),[]).append(strs[i])
        # return list(newdict.values())
        for word in strs:
            newdict.setdefault("".join(sorted(word)),[]).append(word)
        return list(newdict.values())