# 1.05

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def has_cycle(self, head: ListNode|None) -> bool:
        """Find out if the given list has cycle or not.

        Args:
            head: head node of the given linkedlist
        Returns:
            bool: True if the list has cycle, else False
        Time complexity: O(L1) - L1 = total number of nodes in the list
        Space complexity: O(1)
        """

        if head is None:
            return False

        slow, fast = head, head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

            if slow is fast:
                return True

        return False

s = Solution()

def build(values, pos):
    dummy = ListNode()
    curr = dummy
    nodes = []
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
        nodes.append(curr)

    if pos >= 0:
        curr.next = nodes[pos]

    return dummy.next

assert s.has_cycle(None) == False
assert s.has_cycle(build([1], 0)) == True
assert s.has_cycle(build([1], -1)) == False
assert s.has_cycle(build([1,2,], -1)) == False
assert s.has_cycle(build([1,2], 1)) == True
assert s.has_cycle(build([1,2], 0)) == True
print("all tests passed")
