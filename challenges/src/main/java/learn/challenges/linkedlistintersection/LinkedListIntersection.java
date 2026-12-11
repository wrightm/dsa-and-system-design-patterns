package learn.challenges.linkedlistintersection;

import java.util.HashSet;
import learn.challenges.linkedlistreversal.ListNode;

public class LinkedListIntersection {
  public static ListNode<Integer> linked_list_intersection(
      ListNode<Integer> head_A, ListNode<Integer> head_B) {
    return intersectionN(head_A, head_B);
  }

  static ListNode<Integer> intersectionN(ListNode<Integer> headA, ListNode<Integer> headB) {
    ListNode<Integer> ptrA = headA;
    ListNode<Integer> ptrB = headB;
    // Write your code here
    while (ptrA != ptrB) {
      ptrA = (ptrA != null) ? ptrA.next : headB;
      ptrB = (ptrB != null) ? ptrB.next : headA;
    }
    return ptrA;
  }

  static ListNode<Integer> intersectionNM(ListNode<Integer> headA, ListNode<Integer> headB) {
    ListNode<Integer> ptrA = headA;
    ListNode<Integer> ptrB = headB;
    while (ptrA != null) {
      while (ptrB != null) {
        if (ptrA == ptrB) {
          return ptrA;
        }
        ptrB = ptrB.next;
      }
      ptrA = ptrA.next;
      ptrB = headB;
    }
    return null;
  }

  static ListNode<Integer> intersection2N(ListNode<Integer> headA, ListNode<Integer> headB) {
    ListNode<Integer> ptrA = headA;
    ListNode<Integer> ptrB = headB;

    HashSet<ListNode<Integer>> aPtrs = new HashSet<>();

    while (ptrA != null) {
      aPtrs.add(ptrA);
      ptrA = ptrA.next;
    }

    while (ptrB != null) {
      if (aPtrs.contains(ptrB)) {
        return ptrB;
      }
      ptrB = ptrB.next;
    }
    return null;
  }
}
