class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strings = {}
        strs = sorted(strs)
        for s in strs:
            sorts = ''.join(sorted(s))
            if sorts not in strings:
                strings[sorts] = []
            strings[sorts].append(s)
        return list(strings.values())

