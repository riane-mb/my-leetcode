class Solution(object):
    def findComplement(self, num):
        """
        :type num: int
        :rtype: int
        """
        #convert to binary
        bin_num = bin(num)[2:]

        #flip the bits
        new_bit=''
        for i in range(len(bin_num)):
            if bin_num[i]=='0':
                new_bit+='1'
            else:
                new_bit+='0'
        num = int(new_bit, 2)  
        return num
        






        #binary to decimal
        