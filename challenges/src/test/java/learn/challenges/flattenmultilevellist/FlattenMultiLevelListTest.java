package learn.challenges.flattenmultilevellist;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class FlattenMultiLevelListTest {

  private final FlattenMultiLevelList solution = new FlattenMultiLevelList();

  private static MultiLevelListNode<Integer> list(Integer... values) {
    MultiLevelListNode<Integer> head = null;
    for (int i = values.length - 1; i >= 0; i--) {
      MultiLevelListNode<Integer> node = new MultiLevelListNode<>(values[i]);
      node.next = head;
      head = node;
    }
    return head;
  }

  /** The node at the given position along {@code next}, counting from 0. */
  private static MultiLevelListNode<Integer> at(MultiLevelListNode<Integer> head, int index) {
    MultiLevelListNode<Integer> node = head;
    for (int i = 0; i < index; i++) {
      node = node.next;
    }
    return node;
  }

  /** The values met by following {@code next} only. */
  private static List<Integer> values(MultiLevelListNode<Integer> head) {
    List<Integer> values = new ArrayList<>();
    for (MultiLevelListNode<Integer> node = head; node != null; node = node.next) {
      values.add(node.val);
    }
    return values;
  }

  /** The values of nodes that still have a child after flattening. */
  private static List<Integer> nodesWithAChild(MultiLevelListNode<Integer> head) {
    List<Integer> values = new ArrayList<>();
    for (MultiLevelListNode<Integer> node = head; node != null; node = node.next) {
      if (node.child != null) {
        values.add(node.val);
      }
    }
    return values;
  }

  /**
   * Four levels: 1-5; 2 has 6-7; 4 has 8-9; 7 has 10-11; 11 has 12.
   *
   * <pre>
   * 1 → 2 → 3 → 4 → 5
   *     |       |
   *     6 → 7   8 → 9
   *         |
   *        10 → 11
   *              |
   *             12
   * </pre>
   */
  private static MultiLevelListNode<Integer> fourLevels() {
    MultiLevelListNode<Integer> head = list(1, 2, 3, 4, 5);
    MultiLevelListNode<Integer> six = list(6, 7);
    MultiLevelListNode<Integer> ten = list(10, 11);
    at(head, 1).child = six;
    at(head, 3).child = list(8, 9);
    at(six, 1).child = ten;
    at(ten, 1).child = list(12);
    return head;
  }

  @Test
  void emptyList() {
    assertThat(solution.flatten_multi_level_list(null)).isNull();
  }

  @Test
  void noChildrenLeavesTheListAsItWas() {
    MultiLevelListNode<Integer> head = list(1, 2, 3);
    MultiLevelListNode<Integer> flat = solution.flatten_multi_level_list(head);
    assertThat(flat).isSameAs(head);
    assertThat(values(flat)).containsExactly(1, 2, 3);
  }

  @Test
  void oneNodeWithAChild() {
    MultiLevelListNode<Integer> head = list(1);
    head.child = list(2, 3);
    MultiLevelListNode<Integer> flat = solution.flatten_multi_level_list(head);
    assertThat(values(flat)).containsExactly(1, 2, 3);
    assertThat(nodesWithAChild(flat)).isEmpty();
  }

  @Test
  void eachLevelComesAfterTheOneAbove() {
    MultiLevelListNode<Integer> head = fourLevels();
    MultiLevelListNode<Integer> flat = solution.flatten_multi_level_list(head);
    assertThat(flat).isSameAs(head);
    assertThat(values(flat)).containsExactly(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12);
  }

  /** The course's judge prints child lists too, which is how the second attempt failed. */
  @Test
  void noChildPointerIsLeftBehind() {
    MultiLevelListNode<Integer> flat = solution.flatten_multi_level_list(fourLevels());
    assertThat(nodesWithAChild(flat)).isEmpty();
  }

  /** A child list on the last node of level 1, where the tail starts. */
  @Test
  void childOnTheLastNode() {
    MultiLevelListNode<Integer> head = list(1, 2);
    at(head, 1).child = list(3, 4);
    assertThat(values(solution.flatten_multi_level_list(head))).containsExactly(1, 2, 3, 4);
  }

  /** Two children on level 2: the second must go after the first, not over it. */
  @Test
  void twoChildrenOnOneLevelKeepBoth() {
    MultiLevelListNode<Integer> head = list(1, 2, 3, 4, 5);
    MultiLevelListNode<Integer> six = list(6, 7);
    MultiLevelListNode<Integer> eight = list(8, 9);
    at(head, 1).child = six;
    at(head, 3).child = eight;
    at(six, 1).child = list(10);
    at(eight, 0).child = list(11);
    assertThat(values(solution.flatten_multi_level_list(head)))
        .containsExactly(1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11);
  }
}
