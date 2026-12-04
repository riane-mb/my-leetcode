class Solution(object):
    def firstMatchingIndex(self, s):
        """
        :type s: str
        :rtype: int
        """
        n= len(s)
        i=0
        while(i<n and i<=n-i-1):
            if s[i]==s[n-1-i]:
                return i
            else:
                i+=1
        return -1
        