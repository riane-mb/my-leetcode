class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        stack=set()
        for i in range(len(nums)):
            if nums[i] not in stack:
                stack.add(nums[i])
            else:
                stack.remove(nums[i]) 
        return stack.pop()
                
        
        