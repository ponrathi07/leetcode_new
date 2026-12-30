class Solution:
    def maximumStrongPairXor(self, nums: List[int]) -> int:
        maximum = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if abs(nums[i] - nums[j]) <= min(nums[i], nums[j]):
                    result = nums[i] ^ nums[j]
                    if result > maximum:
                        maximum = result
        return maximum