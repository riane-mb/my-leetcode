class Solution(object):
    def canAliceWin(self, n):
        """
        :type n: int
        :rtype: bool
        """
        a_enlever=10
        tour=0 #0 Alice 1 Bob
        while (n>=a_enlever):
            n-=a_enlever
            tour=not(tour)
            a_enlever-=1
        return bool(tour)

        