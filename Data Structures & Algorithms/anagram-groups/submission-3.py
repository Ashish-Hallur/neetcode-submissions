class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # newdict = {}
        # for word in strs:
        #     newdict.setdefault("".join(sorted(word)),[]).append(word)
        # return list(newdict.values())
        newdict = {}
        for word in strs:
            count = [0] * 26
            for i in word:
                count[ord(i) - ord("a")] += 1
            newdict.setdefault(tuple(count), []).append(word)
        return list(newdict.values())