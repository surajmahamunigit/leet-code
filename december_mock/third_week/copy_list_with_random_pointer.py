# 12.39

class ListNode:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

class Solution:
    def copy_list(self, head: ListNode|None) -> ListNode|None:
        """Make a deep copy of the given list and return it.

        Args:
            head: head node of the given list
        Returns:
            ListNode|None: deep cop of the given linkedlist
        Time complexity: O(n) - n = total number of nodes in the given lists
        Space complexity: O(n)
        """

        copy = {None:None}

        # Walk the list to copy node
        curr = head
        while curr:
            copy[curr] = ListNode(curr.val)
            curr = curr.next

        # Walk list to copy pointers
        curr = head
        while curr:
            copy[curr].next = copy[curr.next]
            copy[curr].random = copy[curr.random]
            curr = curr.next

        return copy[head]

s = Solution()

def list_to_node(values):
    dummy = ListNode()
    curr = dummy
    for val in values:
        curr.next = ListNode(val=val)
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
    result = s.copy_list(list_to_node(values))
    assert node_to_list(result) == expected

check([], [])
check([1], [1])
check([1,2], [1,2])
check([-3,2,-1], [-3,2,-1])
check([1,2,3,4,5,], [1,2,3,4,5])
print("all tests passed")