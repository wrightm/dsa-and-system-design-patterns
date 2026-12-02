package learn.challenges.longestchainofconsecutivenumbers;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import java.util.function.ToIntFunction;
import java.util.stream.Stream;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class LongestChainOfConsecutiveNumbersTest {

  /** Every version, so the slower ones stay an honest reference for the linear one. */
  static Stream<ToIntFunction<ArrayList<Integer>>> versions() {
    LongestChainOfConsecutiveNumbers solution = new LongestChainOfConsecutiveNumbers();
    return Stream.of(
        solution::longest_chain_of_consecutive_numbers,
        solution::sorting,
        solution::bruteForce,
        solution::chainStartsOnly);
  }

  /** A fresh list each time, because the sorting version reorders what it is given. */
  private static ArrayList<Integer> nums(Integer... values) {
    return new ArrayList<>(List.of(values));
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anEmptyArrayHasNoChain(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums())).isZero();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void oneValueIsAChainOfOne(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(42))).isEqualTo(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void everyValueTheSameCountsOnce(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(5, 5, 5))).isEqualTo(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aRepeatInsideAChainNeitherBreaksNorLengthensIt(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(1, 2, 2, 3))).isEqualTo(3);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void negativesAcrossZero(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(1, -1, 0))).isEqualTo(3);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theLongerOfTwoChainsWins(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(9, 1, 4, 7, 3, 2, 8))).isEqualTo(4);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theLongerChainCanHoldTheLargerValues(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(20, 1, 22, 2, 21, 23, 24))).isEqualTo(5);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void noTwoValuesConsecutive(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(10, 30, 20))).isEqualTo(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void alreadySorted(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(1, 2, 3, 4, 5))).isEqualTo(5);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void reverseSorted(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(5, 4, 3, 2, 1))).isEqualTo(5);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void manyCopiesOfAChainsFirstValue(ToIntFunction<ArrayList<Integer>> longest) {
    assertThat(longest.applyAsInt(nums(1, 1, 1, 1, 2, 3))).isEqualTo(3);
  }
}
