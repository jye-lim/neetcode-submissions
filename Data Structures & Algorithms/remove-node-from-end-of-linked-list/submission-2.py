# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, next=head)
        left = dummy
        right = head

        while right is not None and n > 0:
            right = right.next
            n -= 1
        
        while right is not None:
            left = left.next
            right = right.next
        
        left.next = left.next.next
        return dummy.next
            

        # dummy = ListNode()
        # tail = dummy
        # i = 0

        # temp = head
        # j = 0
        # while temp is not None:
        #     temp = temp.next
        #     j += 1

        # while head is not None:
        #     if i == j - n:
        #         head = head.next
        #         i += 1
        #         continue
        #     tail.next = head
        #     tail = tail.next
        #     head = head.next
        #     i += 1
        # return dummy.next