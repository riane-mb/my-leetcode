class Solution(object):
    def getRow(self, rowIndex):
        """
        :type rowIndex: int
        :rtype: List[int]
        """
        if rowIndex==0:
            return [1]
        rowPrec= self.getRow(rowIndex-1)
        rowAct=[]
        for i in range(rowIndex+1):
            if i==0 or i==rowIndex:
                rowAct.append(1)
            else:
                rowAct.append(rowPrec[i-1]+rowPrec[i])
        return rowAct



        