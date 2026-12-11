class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap = {}

        for i,n in enumerate(nums):
            diff = target - n
            if(target-nums[i] in prevMap):
                return [prevMap[diff], i]
            prevMap[n] = i


