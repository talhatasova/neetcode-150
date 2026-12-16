class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        sorted_strs = {}
        for s in strs:
            sorted_s = "".join(sorted(s))
            sorted_strs[sorted_s] = sorted_strs.get(sorted_s, [])
            sorted_strs[sorted_s].append(s)
        return [s for s in sorted_strs.values()]