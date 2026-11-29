# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        slow, fast = dummy, head

        # Advance fast by n steps so the gap between slow and fast is n + 1
        for _ in range(n):
            fast = fast.next

        # Slide both pointers until fast hits the end
        while fast:
            slow = slow.next
            fast = fast.next

        # Skip the target node
        slow.next = slow.next.next
        return dummy.next