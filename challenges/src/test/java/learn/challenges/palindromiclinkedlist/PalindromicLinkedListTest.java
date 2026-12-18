package learn.challenges.palindromiclinkedlist;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.function.Predicate;
import java.util.stream.Stream;
import learn.challenges.linkedlistreversal.ListNode;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class PalindromicLinkedListTest {

  /** Add each version you write here; they all run against every case. */
  static Stream<Predicate<ListNode<Integer>>> versions() {
    return Stream.of(PalindromicLinkedList::palindromic_linked_list);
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

  @ParameterizedTest
  @MethodSource("versions")
  void evenLengthPalindrome(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(1, 2, 2, 1))).isTrue();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oddLengthPalindrome(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(1, 2, 3, 2, 1))).isTrue();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void notAPalindrome(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(1, 2))).isFalse();
    assertThat(f.test(list(1, 2, 3, 4))).isFalse();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneNode(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(7))).isTrue();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void sameValuesDifferentEnds(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(1, 1, 2, 1))).isFalse();
    assertThat(f.test(list(2, 1, 1, 1))).isFalse();
    assertThat(f.test(list(3, 3, 3, 3))).isTrue();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void middleMismatchOnly(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(1, 2, 3, 4, 2, 1))).isFalse();
  }

  /** Integers above 127 are not cached, so equal values are different objects. */
  @ParameterizedTest
  @MethodSource("versions")
  void valuesAboveTheIntegerCache(Predicate<ListNode<Integer>> f) {
    assertThat(f.test(list(1000, 2000, 1000))).isTrue();
    assertThat(f.test(list(1000, 2000, 2000, 1000))).isTrue();
    assertThat(f.test(list(1000, 2000, 3000, 1000))).isFalse();
  }
}
