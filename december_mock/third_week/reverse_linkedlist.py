# 11.27

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverse_list(self, head: ListNode|None) -> ListNode|None:
        """Reverse the given linked list.

        Args:
            head: head node of the given linkedlist
        Returns:
            ListNode|None: head node of the reversed linkedlist
        Time complexity: O(n) - n = total number of nodes in the linkedlist
        Space complexity: O(1)
        """

        if head is None:
            return None

        prev = None
        curr = head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        return prev

s = Solution()

def list_to_node(values):
    """create the linkedlist for the given list values."""
    dummy = ListNode()
    curr = dummy

    for val in values:
        curr.next = ListNode(val=val)
        curr = curr.next
    return curr.next

def node_to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

assert node_to_list(s.reverse_list(list_to_node([]))) == node_to_list(list_to_node([]))
assert node_to_list(s.reverse_list(list_to_node([1]))) == node_to_list(list_to_node([1]))
assert node_to_list(s.reverse_list(list_to_node([1,2]))) == node_to_list(list_to_node([2,1]))
assert node_to_list(s.reverse_list(list_to_node([1,2,3,4]))) == node_to_list(list_to_node([4,3,2,1]))
print("all tests passed")