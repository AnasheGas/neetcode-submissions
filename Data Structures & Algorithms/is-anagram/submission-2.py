class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sorted_T, sorted_S = "".join(sorted(s)), "".join(sorted(t))

        return (sorted_S == sorted_T)