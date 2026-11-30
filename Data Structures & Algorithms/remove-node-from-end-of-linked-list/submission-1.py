# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # count nodes
        count = 0
        curr = head

        while curr:
            count += 1
            curr = curr.next
        
        index = count - n
        prev = None
        node_removed = head

        while index > 0:
            prev, node_removed = node_removed, node_removed.next
            index -= 1

        if not prev:
            temp = node_removed.next
            node_removed.next =None
            return temp
        else:
            prev.next = node_removed.next
            node_removed.next = None
        return head



        