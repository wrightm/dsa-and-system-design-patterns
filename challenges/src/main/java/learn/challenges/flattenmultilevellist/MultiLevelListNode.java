package learn.challenges.flattenmultilevellist;

/**
 * One node of a multi-level linked list: a value, the node after it on the same level, and the head
 * of a list one level down, or null for either.
 */
public class MultiLevelListNode<T> {
  public T val;
  public MultiLevelListNode<T> next;
  public MultiLevelListNode<T> child;

  public MultiLevelListNode(T val) {
    this.val = val;
  }
}
