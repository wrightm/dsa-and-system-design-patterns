package learn.challenges.pairsumsorted;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import java.util.function.BiFunction;
import java.util.stream.Stream;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class PairSumSortedTest {

  /** Both versions, so the brute force stays an honest reference for the two-pointer one. */
  static Stream<BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>>> versions() {
    PairSumSorted solution = new PairSumSorted();
    return Stream.of(solution::pair_sum_sorted, solution::bruteForce, solution::inwardTwoPointer);
  }

  private static ArrayList<Integer> nums(Integer... values) {
    return new ArrayList<>(List.of(values));
  }

  private static void assertPair(ArrayList<Integer> nums, int target, List<Integer> indexes) {
    assertThat(indexes).hasSize(2);
    assertThat(indexes.get(0)).isNotEqualTo(indexes.get(1));
    assertThat(nums.get(indexes.get(0)) + nums.get(indexes.get(1))).isEqualTo(target);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anEmptyArrayHasNoPair(BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    assertThat(find.apply(nums(), 0)).isEmpty();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneValueCannotPairWithItself(
      BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    assertThat(find.apply(nums(5), 10)).isEmpty();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void twoValuesThatMatch(BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    ArrayList<Integer> nums = nums(1, 2);
    assertPair(nums, 3, find.apply(nums, 3));
  }

  @ParameterizedTest
  @MethodSource("versions")
  void twoValuesThatDoNotMatch(BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    assertThat(find.apply(nums(1, 2), 4)).isEmpty();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aRepeatedValueWhereAnyTwoCopiesWork(
      BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    ArrayList<Integer> nums = nums(1, 1, 1);
    assertPair(nums, 2, find.apply(nums, 2));
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneNegativeAndOnePositive(BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    ArrayList<Integer> nums = nums(-4, 1, 3, 8, 10);
    assertPair(nums, 4, find.apply(nums, 4));
  }

  @ParameterizedTest
  @MethodSource("versions")
  void allNegative(BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    ArrayList<Integer> nums = nums(-9, -6, -2);
    assertPair(nums, -8, find.apply(nums, -8));
  }

  @ParameterizedTest
  @MethodSource("versions")
  void thePairIsTheTwoMiddleValues(
      BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    ArrayList<Integer> nums = nums(1, 4, 5, 7, 20);
    assertThat(find.apply(nums, 9)).containsExactlyInAnyOrder(1, 2);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void noPairInALongerArray(BiFunction<ArrayList<Integer>, Integer, ArrayList<Integer>> find) {
    assertThat(find.apply(nums(1, 4, 5, 7, 20), 10)).isEmpty();
  }
}
