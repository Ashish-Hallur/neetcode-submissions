class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        newdict = {}
        for word in strs:
            newdict.setdefault("".join(sorted(word)),[]).append(word)
        return list(newdict.values())