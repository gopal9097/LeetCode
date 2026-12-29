# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def partition(self, head, x):
        small = ListNode(0)
        large = ListNode(0)

        small_tail = small
        large_tail = large

        curr = head

        while curr:
            if curr.val < x:
                small_tail.next = curr
                small_tail = small_tail.next
            else:
                large_tail.next = curr
                large_tail = large_tail.next

            curr = curr.next

        large_tail.next = None
        small_tail.next = large.next

        return small.next