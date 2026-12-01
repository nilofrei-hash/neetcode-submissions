class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        left, right = [], []
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                left.append(nums[i])
            else:
                right.append(nums[i])
        return left + right 
        