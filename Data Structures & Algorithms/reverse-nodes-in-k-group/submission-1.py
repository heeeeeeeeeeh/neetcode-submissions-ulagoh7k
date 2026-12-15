# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        prevGroup = dummy
        while True:
            kth = getKth(prevGroup, k)
            if not kth:
                break
            
            nextGroup = kth.next
            prev = nextGroup
            cur = prevGroup.next
            while cur != nextGroup:
                tmp = cur.next
                cur.next = prev
                prev = cur
                cur = tmp
            tmp = prevGroup.next
            prevGroup.next = kth
            prevGroup = tmp
        return dummy.next
    
def getKth(head, k):
    while k > 0 and head:
        k -= 1
        head = head.next
    return head
