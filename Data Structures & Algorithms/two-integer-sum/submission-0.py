class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
       # I've done this one before but I just did the brute force O(n^2) method
       # Not pog.

        seen = {}

        for i, v in enumerate(nums):
            complement = target - v

            if complement in seen:
                return [seen.get(complement), i]

            # I we need to add the next value we are iterating over AFTER
            # we check the complement to avoid finding the complement where
            # i == j
            seen[v] = i
    
        
         