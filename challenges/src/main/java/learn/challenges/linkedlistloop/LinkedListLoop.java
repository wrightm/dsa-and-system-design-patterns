package learn.challenges.linkedlistloop;

import java.util.HashSet;
import learn.challenges.linkedlistreversal.ListNode;

public class LinkedListLoop {

  public static Boolean linked_list_loop(ListNode<Integer> head) {
    return hashSetSolution(head);
  }

  static Boolean fastSlow(ListNode<Integer> head) {
    ListNode<Integer> slow = head;
    ListNode<Integer> fast = head;

    while (fast != null && fast.next != null && fast.next.next != null) {
      slow = slow.next;
      fast = fast.next.next;

      if (slow == fast) {
        return true;
      }
    }

    return false;
  }

  public static Boolean hashSetSolution(ListNode<Integer> head) {
    ListNode<Integer> copyHead = head;
    HashSet<ListNode<Integer>> visited = new HashSet<>();
    while (copyHead != null) {
      visited.add(copyHead);
      copyHead = copyHead.next;

      if (visited.contains(copyHead)) {
        return true;
      }
    }

    return false;
  }
}
