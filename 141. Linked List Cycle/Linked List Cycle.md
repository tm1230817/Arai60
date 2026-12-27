# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited_node = set()
        current_node = head

        while current_node:
            if current_node in visited_node:
                return True
            visited_node.add(current_node)
            current_node = current_node.next
        return False

感想
リンク配列というものをほぼ知らず、調べるところから開始したため、とても時間がかかった。
リンク配列の作成、ノード追加、削除まで学んだうえで、本問題に戻ってきたら問題の理解はできた。

Step1ではテストケースを通過するコードを作成できず、ほかの方のコードを確認後に実装した。



Step3

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited_nodes = set()
        node = head

        while node is not None:
            if node in visited_nodes:
                return True
            visited_nodes.add(node)
            node = node.next
        return False
