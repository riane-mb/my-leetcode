class Solution(object):
    def licenseKeyFormatting(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """
        sans_dash = s.replace('-', '')
        sans_dash_et_upper= sans_dash.upper()
        #5F3Z2E9W
        nbr_dash= len(sans_dash_et_upper)//k # 2
        restant=len(sans_dash_et_upper) - nbr_dash*k #0
        nvl_s=sans_dash_et_upper[:restant]
        j=restant
        for i in range(nbr_dash):
            if j!=0:
                nvl_s+='-'
            nvl_s+= sans_dash_et_upper[j:j+k]
            j+=k
        return nvl_s




        