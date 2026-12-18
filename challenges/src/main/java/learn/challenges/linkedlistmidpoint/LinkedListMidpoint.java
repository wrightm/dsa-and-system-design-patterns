package learn.challenges.linkedlistmidpoint;

import learn.challenges.linkedlistreversal.ListNode;

public class LinkedListMidpoint {

  public static ListNode<Integer> linked_list_midpoint(ListNode<Integer> head) {
    ListNode<Integer> slow = head;
    ListNode<Integer> fast = head;

    while (fast != null && fast.next != null) {
      slow = slow.next;
      fast = fast.next.next;
    }
    return slow;
  }
}
