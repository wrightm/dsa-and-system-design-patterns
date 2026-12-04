package learn.challenges.linkedlistreversal;

/** One node of a singly linked list: a value and the node after it, or null at the end. */
public class ListNode<T> {
  public T val;
  public ListNode<T> next;

  public ListNode(T val) {
    this.val = val;
  }
}
