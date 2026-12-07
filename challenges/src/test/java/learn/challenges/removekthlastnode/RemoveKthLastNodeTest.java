package learn.challenges.removekthlastnode;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import java.util.function.BiFunction;
import java.util.stream.Stream;
import learn.challenges.linkedlistreversal.ListNode;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class RemoveKthLastNodeTest {

  /** The public name, the version that counts the length first, and the leader and trailer. */
  static Stream<BiFunction<ListNode<Integer>, Integer, ListNode<Integer>>> versions() {
    RemoveKthLastNode solution = new RemoveKthLastNode();
    return Stream.of(
        solution::remove_kth_last_node,
        solution::removeKthLastNode2n,
        solution::removeKthLastNodeN);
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

  private static List<Integer> values(ListNode<Integer> head) {
    List<Integer> values = new ArrayList<>();
    for (ListNode<Integer> node = head; node != null; node = node.next) {
      values.add(node.val);
    }
    return values;
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theLastNode(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9, 4, 8), 1))).containsExactly(6, 1, 9, 4);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aNodeInTheMiddle(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9, 4, 8), 2))).containsExactly(6, 1, 9, 8);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void countingFromTheFrontWouldRemoveTheWrongNode(
      BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9, 4, 8), 3))).containsExactly(6, 1, 4, 8);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theSecondNode(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9, 4, 8), 4))).containsExactly(6, 9, 4, 8);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theHeadWhenKIsTheLength(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9, 4, 8), 5))).containsExactly(1, 9, 4, 8);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theHeadOfTwoNodes(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1), 2))).containsExactly(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theLastOfTwoNodes(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1), 1))).containsExactly(6);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theOnlyNodeLeavesAnEmptyList(
      BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(remove.apply(list(6), 1)).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void kLargerThanTheLengthChangesNothing(
      BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9), 4))).containsExactly(6, 1, 9);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void kOfZeroChangesNothing(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9), 0))).containsExactly(6, 1, 9);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aNegativeKChangesNothing(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(values(remove.apply(list(6, 1, 9), -1))).containsExactly(6, 1, 9);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void kOfZeroOnAnEmptyListStaysEmpty(
      BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(remove.apply(null, 0)).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anEmptyListStaysEmpty(BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    assertThat(remove.apply(null, 1)).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theOtherNodesAreTheSameObjects(
      BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    ListNode<Integer> first = new ListNode<>(6);
    ListNode<Integer> second = new ListNode<>(1);
    ListNode<Integer> third = new ListNode<>(9);
    first.next = second;
    second.next = third;

    ListNode<Integer> result = remove.apply(first, 2);

    assertThat(result).isSameAs(first);
    assertThat(first.next).isSameAs(third);
    assertThat(third.next).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void everyKForEveryLengthUpToEight(
      BiFunction<ListNode<Integer>, Integer, ListNode<Integer>> remove) {
    for (int length = 1; length <= 8; length++) {
      for (int k = 1; k <= length; k++) {
        Integer[] input = new Integer[length];
        List<Integer> expected = new ArrayList<>();
        for (int i = 0; i < length; i++) {
          input[i] = i + 1;
          if (i != length - k) {
            expected.add(i + 1);
          }
        }

        assertThat(values(remove.apply(list(input), k)))
            .as("length %d, k %d", length, k)
            .isEqualTo(expected);
      }
    }
  }
}
