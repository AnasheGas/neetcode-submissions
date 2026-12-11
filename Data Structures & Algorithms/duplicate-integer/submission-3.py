class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        hashsetNums = set(nums)
        
        if (len(hashsetNums) != len(nums)):
            return True
        

        return False
        