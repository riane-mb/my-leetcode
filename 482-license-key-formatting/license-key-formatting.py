class Solution(object):
    def licenseKeyFormatting(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        sans_dash_et_upper= s.replace('-', '').upper()
        nbr_dash= len(sans_dash_et_upper)//k 
        restant=len(sans_dash_et_upper)%k
        nvl_s=sans_dash_et_upper[:restant]
        j=restant
        for _ in range(nbr_dash):
            if j!=0:
                nvl_s+='-'
            nvl_s+= sans_dash_et_upper[j:j+k]
            j+=k
        return nvl_s




        