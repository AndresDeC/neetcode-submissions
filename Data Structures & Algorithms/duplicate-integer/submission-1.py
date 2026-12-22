# Make a solution for an array of numbers in the best time possible
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Create hashset
        hashset = set()

        # Check each number while adding it to the hashset to see if they repeat 
        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False
