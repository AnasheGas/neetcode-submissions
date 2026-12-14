class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, val in enumerate(nums):
            if(target - nums[i] in seen):
                x = seen[target - nums[i]]
                return [x, i]
            seen[val] = i
        
        