class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = {}

        for i, n in enumerate(nums):
            pair = target - n
            
            if pair in nums_dict:
                return [nums_dict[pair], i]
            nums_dict[n] = i