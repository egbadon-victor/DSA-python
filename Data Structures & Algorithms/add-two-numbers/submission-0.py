# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1, curr2 = l1, l2
        head = res =  ListNode(0)
        carry = 0

        while curr1 or curr2 or carry:
            val1 = curr1.val if curr1 else 0
            val2 = curr2.val if curr2 else 0

            curr_sum = val1 + val2 + carry

            if curr_sum > 9:
                carry = curr_sum // 10
                curr_sum %= 10
            else:
                carry = 0
            res.next = ListNode(curr_sum)

            curr1 = curr1.next if curr1 else None
            curr2 = curr2.next if curr2 else None
            res = res.next
        

        return head.next

            
        