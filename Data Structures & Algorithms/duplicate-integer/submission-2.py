from collections import Counter
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        counter = Counter()
        for n in nums:
            counter[n] += 1
            if counter[n] > 1:
                return True
        return False
