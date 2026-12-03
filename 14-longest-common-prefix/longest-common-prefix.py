class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        res=""
        i=0
        len_min= min(len(strs[i]) for i in range(len(strs)))
        for i in range(len_min):
            #i eme lettre
            letter=strs[0][i]
            for k in range (1,len(strs)):
                #k eme mot
                if strs[k][i]!=letter:
                    return res
            res+=letter
        return res

        