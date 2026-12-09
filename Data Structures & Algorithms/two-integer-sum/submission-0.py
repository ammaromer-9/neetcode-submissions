class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hm = {}
        seen = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in hm:
                return [hm[diff], i]
            hm[n] = i


            
