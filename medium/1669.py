"""1669. Merge In Between Linked Lists"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeInBetween(
        self, list1: ListNode, a: int, b: int, list2: ListNode
    ) -> ListNode:
        start: ListNode | None = list1

        for _ in range(a - 1):
            assert start is not None
            start = start.next

        end = start

        for _ in range(b - a + 2):
            assert end is not None
            end = end.next

        assert start is not None
        assert end is not None
        start.next = list2

        while list2.next:
            list2 = list2.next

        list2.next = end

        return list1
