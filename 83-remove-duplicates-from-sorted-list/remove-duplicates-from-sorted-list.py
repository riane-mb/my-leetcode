# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if head is None: 
            return None
        maillon=head
        while (maillon.next!=None):
            if maillon.next.val==maillon.val:
                maillon.next=maillon.next.next
            
            else:
                maillon=maillon.next
            
        return head
        