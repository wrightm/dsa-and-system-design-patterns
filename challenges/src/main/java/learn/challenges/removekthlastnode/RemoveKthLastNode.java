package learn.challenges.removekthlastnode;

import learn.challenges.linkedlistreversal.ListNode;

public class RemoveKthLastNode {
  public ListNode<Integer> remove_kth_last_node(ListNode<Integer> head, int k) {
    return removeKthLastNodeN(head, k);
  }

  public ListNode<Integer> removeKthLastNode2n(ListNode<Integer> head, int k) {
    // get size of list
    int n = 0;
    ListNode<Integer> currentNode = head;
    while (currentNode != null) {
      currentNode = currentNode.next;
      n++;
    }

    ListNode<Integer> nodeToDelete = head;
    ListNode<Integer> prevNode = null;

    // find k
    // [6,1,9,4,8]
    // k = 2, n = 5
    // count < 3
    int count = 0;
    int indexToDelete = n - k;
    while (count < indexToDelete && nodeToDelete != null) {
      prevNode = nodeToDelete;
      nodeToDelete = prevNode.next;
      count++;
    }

    // k > than length of list
    if (nodeToDelete == null || indexToDelete < 0) {
      return head;
    }

    // head is to be removed
    if (indexToDelete == 0) {
      return head.next;
    }

    // delete k
    prevNode.next = nodeToDelete.next;

    return head;
  }

  public ListNode<Integer> removeKthLastNodeN(ListNode<Integer> head, int k) {

    // k has to be at least 1: the last node is k = 1
    if (k <= 0) {
      return head;
    }

    ListNode<Integer> trailing = head;
    ListNode<Integer> leader = head;

    int count = 0;
    // [6,1]
    while (leader != null) {
      if (count <= k) {
        leader = leader.next;
      } else {
        leader = leader.next;
        trailing = trailing.next;
      }
      count++;
    }

    if (count == k) {
      return head.next;
    }

    if (k > count) {
      return head;
    }
    trailing.next = trailing.next.next;

    return head;
  }
}
