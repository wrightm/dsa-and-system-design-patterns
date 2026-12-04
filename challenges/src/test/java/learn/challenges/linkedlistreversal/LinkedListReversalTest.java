package learn.challenges.linkedlistreversal;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import java.util.ArrayList;
import java.util.List;
import java.util.function.UnaryOperator;
import java.util.stream.Stream;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class LinkedListReversalTest {

  /** Both versions: the recursive one behind the public name, and the loop. */
  static Stream<UnaryOperator<ListNode<Integer>>> versions() {
    LinkedListReversal solution = new LinkedListReversal();
    return Stream.of(LinkedListReversal::linked_list_reversal, solution::linked_list_reversal2);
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

  private static ListNode<Integer> countingUpTo(int length) {
    ListNode<Integer> head = null;
    for (int i = length; i >= 1; i--) {
      ListNode<Integer> node = new ListNode<>(i);
      node.next = head;
      head = node;
    }
    return head;
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anEmptyListStaysEmpty(UnaryOperator<ListNode<Integer>> reverse) {
    assertThat(reverse.apply(null)).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aSingleNodeIsItsOwnReversal(UnaryOperator<ListNode<Integer>> reverse) {
    ListNode<Integer> only = new ListNode<>(7);

    ListNode<Integer> reversed = reverse.apply(only);

    assertThat(reversed).isSameAs(only);
    assertThat(reversed.next).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void twoNodesSwap(UnaryOperator<ListNode<Integer>> reverse) {
    assertThat(values(reverse.apply(list(1, 2)))).containsExactly(2, 1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void fourNodesComeBackInReverseOrder(UnaryOperator<ListNode<Integer>> reverse) {
    assertThat(values(reverse.apply(list(3, 8, 5, 2)))).containsExactly(2, 5, 8, 3);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void repeatedValuesKeepTheirPlaces(UnaryOperator<ListNode<Integer>> reverse) {
    assertThat(values(reverse.apply(list(4, 4, 9, 4)))).containsExactly(4, 9, 4, 4);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theSameNodesAreReusedNotCopied(UnaryOperator<ListNode<Integer>> reverse) {
    ListNode<Integer> first = new ListNode<>(3);
    ListNode<Integer> middle = new ListNode<>(8);
    ListNode<Integer> last = new ListNode<>(5);
    first.next = middle;
    middle.next = last;

    ListNode<Integer> reversed = reverse.apply(first);

    assertThat(reversed).isSameAs(last);
    assertThat(last.next).isSameAs(middle);
    assertThat(middle.next).isSameAs(first);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theOldHeadBecomesTheEnd(UnaryOperator<ListNode<Integer>> reverse) {
    ListNode<Integer> head = list(3, 8, 5, 2);

    reverse.apply(head);

    assertThat(head.next).isNull();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void reversingTwiceGivesTheOriginalOrder(UnaryOperator<ListNode<Integer>> reverse) {
    assertThat(values(reverse.apply(reverse.apply(list(3, 8, 5, 2))))).containsExactly(3, 8, 5, 2);
  }

  @Test
  void theLoopReversesAMillionNodes() {
    ListNode<Integer> reversed =
        new LinkedListReversal().linked_list_reversal2(countingUpTo(1_000_000));

    assertThat(reversed.val).isEqualTo(1_000_000);
    assertThat(values(reversed)).hasSize(1_000_000).endsWith(1);
  }

  @Test
  void theRecursiveVersionRunsOutOfStackOnAMillionNodes() {
    ListNode<Integer> head = countingUpTo(1_000_000);

    assertThatThrownBy(() -> LinkedListReversal.linked_list_reversal(head))
        .isInstanceOf(StackOverflowError.class);
  }
}
