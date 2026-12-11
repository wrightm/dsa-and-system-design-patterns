package learn.challenges.lrucache;

import java.util.HashMap;
import java.util.Map;

class LRUCache {

  private class ListNode<T> {
    private T key;
    private T val;
    private ListNode<T> next;
    private ListNode<T> prev;
  }

  private ListNode<Integer> head = new ListNode<>();
  private ListNode<Integer> tail = new ListNode<>();

  private Map<Integer, ListNode<Integer>> keyValues = new HashMap<>();

  private Integer capacity;

  public LRUCache(Integer capacity) {
    this.capacity = capacity;

    head.next = tail;
    tail.prev = head;
  }

  public Integer get(Integer key) {
    if (!keyValues.containsKey(key)) {
      return -1;
    }

    ListNode<Integer> node = keyValues.get(key);

    addToEnd(node);

    return node.val;
  }

  public void put(Integer key, Integer value) {
    if (keyValues.containsKey(key)) {
      ListNode<Integer> node = keyValues.get(key);
      node.key = key;
      node.val = value;

      keyValues.put(key, node);

      addToEnd(node);
    } else {
      if (keyValues.size() == capacity) {
        ListNode<Integer> nextNode = head.next;
        keyValues.remove(head.next.key);

        head.next = nextNode.next;
        nextNode.next.prev = head;

        ListNode<Integer> node = new ListNode<>();
        node.key = key;
        node.val = value;
        keyValues.put(key, node);

        addtoTail(node);
      } else {
        ListNode<Integer> node = new ListNode<>();
        node.key = key;
        node.val = value;
        keyValues.put(key, node);

        addtoTail(node);
      }
    }
    return;
  }

  private void addToEnd(ListNode<Integer> node) {
    ListNode<Integer> nextNode = node.next;
    ListNode<Integer> prevNode = node.prev;

    prevNode.next = nextNode;
    nextNode.prev = prevNode;

    addtoTail(node);
  }

  private void addtoTail(ListNode<Integer> node) {
    ListNode<Integer> tailPrev = tail.prev;
    tail.prev = node;
    tailPrev.next = node;

    node.next = tail;
    node.prev = tailPrev;
  }
}
