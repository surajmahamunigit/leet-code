# 12.06

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def remove_nth_node(self, head: ListNode|None, n: int) -> ListNode|None:
        """Remove the nth node from the end of the list and return list.

        Args:
            head: head node of the given list
            n: node to remove from end of the linkedlist
        Returns:
            ListNode|None: remove the nth node from the end of the list and return list
        Time complexity: O(n) - n = total number of nodes in the linkedlist
        Space complexity: O(1)
        """

        if head is None:
            return None

        # find the previous node of nth node from end
        dummy = ListNode(next=head)
        slow = dummy
        fast = head
        while fast and n > 0:
            fast = fast.next
            n -= 1

        while fast:
            slow = slow.next
            fast = fast.next

        slow.next = slow.next.next

        return dummy.next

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

def check(values, n, expected):
    assert node_to_list(s.remove_nth_node(list_to_node(values), n)) == expected

check([], 1, [])
check([1],1, [])
check([1,2], 2, [2])
check([1,2],1, [1])
check([1,2,3,4], 4, [2,3,4])
check([1,2,3,4], 3, [1,3,4])
print("all tests passed")