class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        sortedNum = sorted(nums)
        print(sortedNum)

        for i in range(len(sortedNum) - 1):
            if (sortedNum[i] == sortedNum[i+1]):
                return True
        return False
        