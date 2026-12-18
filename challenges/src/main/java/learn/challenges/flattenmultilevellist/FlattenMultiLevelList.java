package learn.challenges.flattenmultilevellist;

public class FlattenMultiLevelList {

  public MultiLevelListNode<Integer> flatten_multi_level_list(MultiLevelListNode<Integer> head) {
    MultiLevelListNode<Integer> newHead = head;
    MultiLevelListNode<Integer> tail = head;

    if (head == null) {
      return head;
    }

    while (tail.next != null) {
      tail = tail.next;
    }

    while (newHead != null) {
      MultiLevelListNode<Integer> child = newHead.child;

      if (child != null) {
        tail = appendToTail(child, tail);
        newHead.child = null;
      }

      newHead = newHead.next;
    }

    return head;
  }

  private MultiLevelListNode<Integer> appendToTail(
      MultiLevelListNode<Integer> currentNodeChild, MultiLevelListNode<Integer> tail) {
    tail.next = currentNodeChild;

    while (tail.next != null) {
      tail = tail.next;
    }
    return tail;
  }
}
