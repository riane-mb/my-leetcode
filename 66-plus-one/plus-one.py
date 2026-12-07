class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        strs="".join(str(d) for d in digits)
        inte=int(strs)+1
        return [int(c) for c in str(inte)]
        