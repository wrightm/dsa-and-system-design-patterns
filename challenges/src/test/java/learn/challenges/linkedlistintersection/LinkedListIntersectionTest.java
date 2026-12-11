package learn.challenges.linkedlistintersection;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.function.BinaryOperator;
import java.util.stream.Stream;
import learn.challenges.linkedlistreversal.ListNode;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class LinkedListIntersectionTest {

  /** The public name, the pointer swap, the nested loops and the set of nodes. */
  static Stream<BinaryOperator<ListNode<Integer>>> versions() {
    return Stream.of(
        LinkedListIntersection::linked_list_intersection,
        LinkedListIntersection::intersectionN,
        LinkedListIntersection::intersectionNM,
        LinkedListIntersection::intersection2N);
  }

  private static ListNode<Integer> list(Integer... values) {
    return onto(null, values);
  }

  /** New nodes holding the values, with the last one pointing at the given tail. */
  private static ListNode<Integer> onto(ListNode<Integer> tail, Integer... values) {
    ListNode<Integer> head = tail;
    for (int i = values.length - 1; i >= 0; i--) {
      ListNode<Integer> node = new ListNode<>(values[i]);
      node.next = head;
      head = node;
    }
    return head;
  }

  @ParameterizedTest
  @MethodSource("versions")
  void twoListsThatJoinInTheMiddle(BinaryOperator<ListNode<Integer>> intersection) {
    ListNode<Integer> shared = list(5, 2, 9);
    assertThat(intersection.apply(onto(shared, 3, 7), onto(shared, 4))).isSameAs(shared);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theLongerListSecond(BinaryOperator<ListNode<Integer>> intersection) {
    ListNode<Integer> shared = list(5, 2, 9);
    assertThat(intersection.apply(onto(shared, 4), onto(shared, 3, 7))).isSameAs(shared);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void equalValuesInDifferentNodesAreNotAnIntersection(
      BinaryOperator<ListNode<Integer>> intersection) {
    assertThat(intersection.apply(list(3, 7, 5), list(4, 5))).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void noIntersectionWhenTheListsAreTheSameLength(BinaryOperator<ListNode<Integer>> intersection) {
    assertThat(intersection.apply(list(3, 7, 5), list(3, 7, 5))).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theyJoinAtTheLastNode(BinaryOperator<ListNode<Integer>> intersection) {
    ListNode<Integer> shared = list(9);
    assertThat(intersection.apply(onto(shared, 3, 7, 5), onto(shared, 4))).isSameAs(shared);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneListIsTheTailOfTheOther(BinaryOperator<ListNode<Integer>> intersection) {
    ListNode<Integer> shorter = list(5, 2, 9);
    assertThat(intersection.apply(onto(shorter, 3, 7), shorter)).isSameAs(shorter);
    assertThat(intersection.apply(shorter, onto(shorter, 3, 7))).isSameAs(shorter);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theSameListTwice(BinaryOperator<ListNode<Integer>> intersection) {
    ListNode<Integer> head = list(6, 1);
    assertThat(intersection.apply(head, head)).isSameAs(head);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anEmptyListIntersectsNothing(BinaryOperator<ListNode<Integer>> intersection) {
    assertThat(intersection.apply(null, null)).isNull();
    assertThat(intersection.apply(null, list(6, 1))).isNull();
    assertThat(intersection.apply(list(6, 1), null)).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void everyShapeUpToFourNodesBeforeTheJoin(BinaryOperator<ListNode<Integer>> intersection) {
    for (int sharedLength = 0; sharedLength <= 3; sharedLength++) {
      for (int beforeA = 0; beforeA <= 4; beforeA++) {
        for (int beforeB = 0; beforeB <= 4; beforeB++) {
          ListNode<Integer> shared = list(new Integer[sharedLength]);
          ListNode<Integer> a = onto(shared, new Integer[beforeA]);
          ListNode<Integer> b = onto(shared, new Integer[beforeB]);
          assertThat(intersection.apply(a, b))
              .as("shared %d, before A %d, before B %d", sharedLength, beforeA, beforeB)
              .isSameAs(shared);
        }
      }
    }
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theListsAreLeftAsTheyWere(BinaryOperator<ListNode<Integer>> intersection) {
    ListNode<Integer> shared = list(5, 2, 9);
    ListNode<Integer> a = onto(shared, 3, 7);
    ListNode<Integer> b = onto(shared, 4);
    intersection.apply(a, b);
    assertThat(a.next.next).isSameAs(shared);
    assertThat(b.next).isSameAs(shared);
    assertThat(shared.next.next.next).isNull();
  }
}
