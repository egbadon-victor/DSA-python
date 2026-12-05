# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        def mergeTwoLists(list1, list2):
            if not list2: return list1
            curr1 = list1
            curr2 = list2
            head = dummy = ListNode()

            while curr1 and curr2:
                if curr1.val > curr2.val:
                    dummy.next, curr2 = curr2, curr2.next
                else:
                    dummy.next, curr1 = curr1, curr1.next
                dummy = dummy.next
            if curr1:
                dummy.next = curr1
            if curr2:
                dummy.next = curr2

            return head.next

        if len(lists) == 0: return None
        while len(lists) > 1:
            res = []
            for i in range(0,len(lists),2):
                l1 = lists[i]
                l2 = lists[i+1] if i+1 < len(lists) else None
                res.append(mergeTwoLists(l1, l2))
            lists = res

        return lists[0]
        