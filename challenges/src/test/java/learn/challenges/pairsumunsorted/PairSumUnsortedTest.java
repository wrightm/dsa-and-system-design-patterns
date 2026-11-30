package learn.challenges.pairsumunsorted;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class PairSumUnsortedTest {

  private static ArrayList<Integer> nums(Integer... values) {
    return new ArrayList<>(List.of(values));
  }

  private static ArrayList<Integer> find(ArrayList<Integer> nums, int target) {
    return new PairSumUnsorted().pair_sum_unsorted(nums, target);
  }

  private static void assertPair(ArrayList<Integer> nums, int target) {
    List<Integer> indexes = find(nums, target);
    assertThat(indexes).hasSize(2);
    assertThat(indexes.get(0)).isNotEqualTo(indexes.get(1));
    assertThat(nums.get(indexes.get(0)) + nums.get(indexes.get(1))).isEqualTo(target);
  }

  @Test
  void tooFewValuesHaveNoPair() {
    assertThat(find(nums(), 0)).isEmpty();
    assertThat(find(nums(4), 8)).isEmpty();
  }

  @Test
  void twoValues() {
    assertPair(nums(9, 2), 11);
    assertThat(find(nums(9, 2), 10)).isEmpty();
  }

  @Test
  void aValueIsNotPairedWithItself() {
    assertThat(find(nums(3, 5), 6)).isEmpty();
  }

  @Test
  void twoEqualValuesAtDifferentIndexesAreAPair() {
    assertThat(find(nums(3, 3), 6)).containsExactlyInAnyOrder(0, 1);
  }

  @Test
  void negativeValuesAndATargetOfZero() {
    assertThat(find(nums(-4, 9, 4), 0)).containsExactlyInAnyOrder(0, 2);
  }

  @Test
  void thePairIsTheFirstAndLastIndex() {
    assertThat(find(nums(5, 1, 8, -2), 3)).containsExactlyInAnyOrder(0, 3);
  }

  @Test
  void severalValidPairs() {
    assertPair(nums(5, -2, 9, 4, 3, 1), 7);
  }

  @Test
  void theInputIsLeftAsItWas() {
    ArrayList<Integer> nums = nums(5, -2, 9, 4);
    find(nums, 7);
    assertThat(nums).containsExactly(5, -2, 9, 4);
  }
}
