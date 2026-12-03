from collections import Counter
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = Counter(s)
        for c in t:
            s_count[c] -= 1
            if s_count[c] < 0:
                return False
        if s_count.total() > 0:
            return False
        return True