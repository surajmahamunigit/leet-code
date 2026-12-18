# 10.15

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorder_list(self, head: ListNode|None) -> None:
        """Reorder the given list.

        Args:
            head: head node of the given list
        Returns:
            None: Reorders list in a place
        Time complexity: O(n) - n = total number of nodes in the given linkedlist
        Space complexity: O(1)
        """

        # l1 -> l2 -> l2 -> l4

        if head is None:
            return None

        # find the middle node
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # reverse the second half
        prev = None
        curr = slow.next
        slow.next = None
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        # reorder
        l1 = head
        l2 = prev

        while l2:
            temp1 = l1.next
            temp2 = l2.next

            l1.next = l2
            l2.next = temp1

            l1 = temp1
            l2 = temp2

s = Solution()

def list_to_node(values):
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val)
        curr = curr.next
    return dummy.next

def node_to_list(head):
    out = []
    curr = head
    while curr:
        out.append(curr.val)
        curr = curr.next
    return out

def check(values, expected):
    head = list_to_node(values)
    s.reorder_list(head)
    assert node_to_list(head) == expected

check([], [])
check([1], [1])
check([1,2], [1,2])
check([1,2,3], [1,3,2])
check([1,2,3,4], [1,4,2,3])
print("all tests passed")

