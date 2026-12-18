# 1.02

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def add_lists(self, l1: ListNode|None, l2: ListNode|None) -> ListNode|None:
        """Add two given lists and return the sum.
        Both lists are non-empty and represent non-negative integers in reverse order.

        Args:
            l1, l2: given lists representing non-negative integers in reverse order
        Returns:
            ListNode|None: sum of the two list
        Time complexity: O(L1 + L2) - L1, L2 = total number of nodes in l1 and l2
        Space complexity: O(max(L1, L2))
        """

        carry = 0
        dummy = ListNode()
        curr = dummy

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            curr_sum = val1 + val2 + carry
            digit = curr_sum % 10
            carry = curr_sum // 10
            curr.next = ListNode(val=digit)
            curr = curr.next

            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None
        return dummy.next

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

def check(values1, values2, expected):
    result = s.add_lists(list_to_node(values1), list_to_node(values2))
    assert node_to_list(result) == expected


check([1],[1],[2])
check([1],[9],[0, 1])
check([1,2,3],[9,8,7], [0,1,1,1])
print("all tests passed")