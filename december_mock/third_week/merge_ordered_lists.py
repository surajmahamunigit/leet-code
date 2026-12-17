# 12.29

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def merge_list(self, l1: ListNode|None, l2: ListNode|None) -> ListNode|None:
        """Merge the given sorted lists in sorted order.

        Args:
            l1, l2: sorted linked lists to be merged
        Returns:
             ListNode|None: merger the given sorted lists and return it
        Time complexity: O(L1 + L2) - L1, L2 = total number of nodes in l1 and l2
        Space complexity: O(1)
        """

        # l1 , l2

        dummy = ListNode()
        curr = dummy
        while l1 and l2:
            val1 = l1.val
            val2 = l2.val

            if val1 <= val2:
                curr.next = l1
                l1 = l1.next
                curr = curr.next
            else:
                curr.next = l2
                l2 = l2.next
                curr = curr.next

        curr.next = l1 if l1 else l2
        return dummy.next

s = Solution()

def list_to_node(values):
    """Creates linkedlist from given list values."""
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val=val)
        curr = curr.next
    return dummy.next

def node_to_list(head):
    """Creates list for given linkedlist."""

    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

assert node_to_list(s.merge_list(list_to_node([]), list_to_node([]))) == []
assert node_to_list(s.merge_list(list_to_node([]), list_to_node([1]))) == [1]
assert node_to_list(s.merge_list(list_to_node([1]), list_to_node([1]))) == [1,1]
assert node_to_list(s.merge_list(list_to_node([2]), list_to_node([1]))) == [1,2]
assert node_to_list(s.merge_list(list_to_node([1,3,6]), list_to_node([-1,0,1]))) == [-1,0,1,1,3,6]
print("all tests passed")