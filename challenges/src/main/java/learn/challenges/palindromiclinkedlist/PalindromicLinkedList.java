package learn.challenges.palindromiclinkedlist;

import learn.challenges.linkedlistreversal.ListNode;

public class PalindromicLinkedList {

  public static boolean palindromic_linked_list(ListNode<Integer> head) {
    ListNode<Integer> fromMidpoint = midpoint(head);
    ListNode<Integer> reversedSecondHalf = reverseLinkedList(fromMidpoint);

    while (reversedSecondHalf != null) {
      if (!head.val.equals(reversedSecondHalf.val)) {
        return false;
      }
      head = head.next;
      reversedSecondHalf = reversedSecondHalf.next;
    }

    return true;
  }

  static ListNode<Integer> reverseLinkedList(ListNode<Integer> head) {
    ListNode<Integer> currentHead = head;
    ListNode<Integer> prev = null;
    while (currentHead != null) {
      ListNode<Integer> nextNode = currentHead.next;
      currentHead.next = prev;
      prev = currentHead;
      currentHead = nextNode;
    }

    return prev;
  }

  static ListNode<Integer> midpoint(ListNode<Integer> head) {
    ListNode<Integer> slow = head;
    ListNode<Integer> fast = head;

    while (fast != null && fast.next != null) {
      slow = slow.next;
      fast = fast.next.next;
    }

    return slow;
  }
}
