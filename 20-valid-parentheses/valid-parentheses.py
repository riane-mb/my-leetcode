class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack=[]
        op={'{':0,'(':1,'[':2}
        cl= {'}':0,')':1,']':2}
        if len(s)%2==1:
            return False
        for c in s:
            if c in op :
                stack.append(c)
            else:
                #parenthese fermante
                if stack==[]:
                    return False
                if op[stack[-1]]==cl[c]:
                    stack.pop()
                else :
                    return False
        return stack==[]

        