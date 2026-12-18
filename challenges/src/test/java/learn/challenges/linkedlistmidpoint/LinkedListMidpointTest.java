package learn.challenges.linkedlistmidpoint;

import static org.assertj.core.api.Assertions.assertThat;

import learn.challenges.linkedlistreversal.ListNode;
import org.junit.jupiter.api.Test;

class LinkedListMidpointTest {

  private static ListNode<Integer> list(Integer... values) {
    ListNode<Integer> head = null;
    for (int i = values.length - 1; i >= 0; i--) {
      ListNode<Integer> node = new ListNode<>(values[i]);
      node.next = head;
      head = node;
    }
    return head;
  }

  private static ListNode<Integer> at(ListNode<Integer> head, int index) {
    ListNode<Integer> node = head;
    for (int i = 0; i < index; i++) {
      node = node.next;
    }
    return node;
  }

  @Test
  void emptyList() {
    assertThat(LinkedListMidpoint.linked_list_midpoint(null)).isNull();
  }

  @Test
  void oneNodeIsItsOwnMiddle() {
    ListNode<Integer> head = list(1);
    assertThat(LinkedListMidpoint.linked_list_midpoint(head)).isSameAs(head);
  }

  @Test
  void oddLengthHasOneMiddle() {
    ListNode<Integer> head = list(1, 2, 3, 4, 5);
    assertThat(LinkedListMidpoint.linked_list_midpoint(head)).isSameAs(at(head, 2));
    ListNode<Integer> three = list(1, 2, 3);
    assertThat(LinkedListMidpoint.linked_list_midpoint(three)).isSameAs(at(three, 1));
  }

  /** Two middles: the loop condition stops on the second. */
  @Test
  void evenLengthGivesTheSecondMiddle() {
    ListNode<Integer> head = list(1, 2, 3, 4);
    assertThat(LinkedListMidpoint.linked_list_midpoint(head)).isSameAs(at(head, 2));
    ListNode<Integer> two = list(1, 2);
    assertThat(LinkedListMidpoint.linked_list_midpoint(two)).isSameAs(at(two, 1));
  }

  /** The answer is a node, not a value: equal values elsewhere must not matter. */
  @Test
  void returnsTheNodeNotAnEqualValue() {
    ListNode<Integer> head = list(3, 3, 3, 3, 3);
    assertThat(LinkedListMidpoint.linked_list_midpoint(head)).isSameAs(at(head, 2));
  }
}
