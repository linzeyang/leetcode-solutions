"""19. Remove Nth Node From End of List"""


# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        slow = fast = head

        for _ in range(n - 1):
            assert fast is not None
            fast = fast.next

        assert fast is not None
        if not fast.next:
            assert head is not None
            return head.next

        assert slow is not None
        assert fast is not None
        prev, slow, fast = slow, slow.next, fast.next

        while fast.next:
            assert slow is not None
            assert fast is not None
            assert prev is not None
            fast = fast.next
            slow = slow.next
            prev = prev.next

        assert prev is not None
        assert slow is not None
        prev.next = slow.next

        return head
