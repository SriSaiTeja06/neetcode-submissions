class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # My approach
        count = {}
        for i in nums:
            count[i] = count.get(i, 0) + 1
            if count[i] > 1:
                return True

        return False

        # Hash Set approach
        # seen = set()
        # for num in nums:
        #   if num in seen():
        #       return True
        #   seen.add(num)
        # return False
        
        