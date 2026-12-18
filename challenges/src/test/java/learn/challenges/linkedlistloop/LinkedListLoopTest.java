package learn.challenges.linkedlistloop;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.function.Predicate;
import java.util.stream.Stream;
import learn.challenges.linkedlistreversal.ListNode;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class LinkedListLoopTest {

  /** The public name, fast and slow pointers, and the set of visited nodes. */
  static Stream<Predicate<ListNode<Integer>>> versions() {
    return Stream.of(
        LinkedListLoop::linked_list_loop,
        LinkedListLoop::fastSlow,
        LinkedListLoop::hashSetSolution);
  }

  private static ListNode<Integer> list(Integer... values) {
    ListNode<Integer> head = null;
    for (int i = values.length - 1; i >= 0; i--) {
      ListNode<Integer> node = new ListNode<>(values[i]);
      node.next = head;
      head = node;
    }
    return head;
  }

  /** Points the last node back at the node at the given position, counting from 0. */
  private static ListNode<Integer> loopBackTo(int index, ListNode<Integer> head) {
    ListNode<Integer> target = head;
    for (int i = 0; i < index; i++) {
      target = target.next;
    }
    ListNode<Integer> last = head;
    while (last.next != null) {
      last = last.next;
    }
    last.next = target;
    return head;
  }

  @ParameterizedTest
  @MethodSource("versions")
  void emptyList(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(null)).isFalse();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneNode(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(list(1))).isFalse();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneNodePointingAtItself(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(loopBackTo(0, list(1)))).isTrue();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void noLoop(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(list(1, 2))).isFalse();
    assertThat(hasLoop.test(list(1, 2, 3))).isFalse();
    assertThat(hasLoop.test(list(1, 2, 3, 4, 5, 6))).isFalse();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void loopBackToTheHead(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(loopBackTo(0, list(1, 2)))).isTrue();
    assertThat(hasLoop.test(loopBackTo(0, list(1, 2, 3, 4)))).isTrue();
  }

  /** The worked example: lead-in 1, 2 and a loop of 3, 4, 5, 6. */
  @ParameterizedTest
  @MethodSource("versions")
  void loopBackToTheMiddle(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(loopBackTo(1, list(1, 2, 3, 4)))).isTrue();
    assertThat(hasLoop.test(loopBackTo(2, list(1, 2, 3, 4, 5, 6)))).isTrue();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void lastNodePointingAtItself(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(loopBackTo(4, list(1, 2, 3, 4, 5)))).isTrue();
  }

  /** Different nodes holding equal values are not a loop; the set must compare nodes. */
  @ParameterizedTest
  @MethodSource("versions")
  void equalValuesInDifferentNodes(Predicate<ListNode<Integer>> hasLoop) {
    assertThat(hasLoop.test(list(1, 1))).isFalse();
    assertThat(hasLoop.test(list(7, 7, 7, 7))).isFalse();
  }
}
