class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for ind, num in enumerate(nums):
            hashmap[num] = ind

        for ind, num in enumerate(nums):
            diff = target - num 
            if diff in hashmap and hashmap[diff] != ind:
                return[ind, hashmap[diff]]
        return [] 