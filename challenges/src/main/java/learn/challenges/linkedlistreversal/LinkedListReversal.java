package learn.challenges.linkedlistreversal;

public class LinkedListReversal {
  public static ListNode<Integer> linked_list_reversal(ListNode<Integer> head) {

    if (head == null || head.next == null) {
      return head;
    }

    ListNode<Integer> newHead = linked_list_reversal(head.next);
    head.next.next = head;
    head.next = null;

    return newHead;
  }

  public ListNode<Integer> linked_list_reversal2(ListNode<Integer> head) {
    ListNode<Integer> currentNode = head;
    ListNode<Integer> prevNode = null;

    while (currentNode != null) {
      ListNode<Integer> nextNode = currentNode.next;
      currentNode.next = prevNode;
      prevNode = currentNode;
      currentNode = nextNode;
    }

    return prevNode;
  }
}
