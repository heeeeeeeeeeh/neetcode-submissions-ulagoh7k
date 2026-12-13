# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

def linkedListFindMiddle(head):
    fast, slow = head.next, head
    while fast and fast.next:
        fast = fast.next.next
        slow = slow.next
    res = slow.next
    slow.next = None
    return res

def linkedListReverse(head):
    cur = head
    prev = None
    while cur:
        tmp = cur.next
        cur.next = prev
        prev = cur
        cur = tmp
    return prev

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        head2 = linkedListFindMiddle(head)
        head2 = linkedListReverse(head2)

        cur = head
        cur2 = head2
        while cur2:
            tmp, tmp2 = cur.next, cur2.next
            cur.next = cur2
            cur2.next = tmp
            cur, cur2 = tmp, tmp2
