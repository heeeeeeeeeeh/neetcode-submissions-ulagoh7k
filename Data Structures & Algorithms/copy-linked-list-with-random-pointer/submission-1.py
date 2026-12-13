"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        oldNode = defaultdict(lambda: Node(0))
        oldNode[None] = None
        newHead = Node(0)
        cur = newHead
        while head:
            cur.next = oldNode[head]
            cur = cur.next
            cur.random = oldNode[head.random]
            cur.val = head.val
            head = head.next
        return newHead.next

            