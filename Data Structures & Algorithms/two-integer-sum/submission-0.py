class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        checked = {}
        for i, x in enumerate(nums):
            if x in checked:
                return [checked[x], i]
            checked[target-x] = i
        
                    
        