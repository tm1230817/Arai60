#Step1と同じコード

class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        node = head
        while node:
            while node.next and node.val is node.next.val:
                node.next = node.next.next
            node = node.next
        return head

#重複削除するループ（2つ目のwhile）を関数化
class Solution:
        def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
             def remove_duplicates(node):
                  while node.next and node.val is node.next.val:
                       node.next = node.next.next
                  return node.next

             node = head
             while node:
                  node = remove_duplicates(node)

             return head