class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set() # set of already seen numbers
        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        return False
        