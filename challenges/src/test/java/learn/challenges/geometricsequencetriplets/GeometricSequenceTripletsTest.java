package learn.challenges.geometricsequencetriplets;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import java.util.function.ToIntBiFunction;
import java.util.stream.Stream;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class GeometricSequenceTripletsTest {

  /** Every version, so the slower ones stay an honest reference for the linear one. */
  static Stream<ToIntBiFunction<ArrayList<Integer>, Integer>> versions() {
    GeometricSequenceTriplets solution = new GeometricSequenceTriplets();
    return Stream.of(
        solution::geometric_sequence_triplets,
        solution::bruteForce,
        solution::optimised,
        solution::optimisedFurther);
  }

  private static ArrayList<Integer> nums(Integer... values) {
    return new ArrayList<>(List.of(values));
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anEmptyArrayHasNoTriplets(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(), 5)).isZero();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void twoValuesCannotMakeATriplet(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(1, 5), 5)).isZero();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theSmallestTriplet(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(1, 5, 25), 5)).isEqualTo(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void equalValuesInDifferentPlacesAreDifferentTriplets(
      ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(5, 1, 5, 25, 5, 25), 5)).isEqualTo(3);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void partnersOnEachSideMultiply(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(1, 1, 5, 25, 25, 25), 5)).isEqualTo(6);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void theRightValuesInTheWrongOrder(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(25, 5, 1), 5)).isZero();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void addingTheRatioIsNotMultiplyingByIt(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(5, 10, 15), 5)).isZero();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aMiddleThatDoesNotDivideByTheRatio(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(1, 7, 35), 5)).isZero();
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aRatioOfOneDoesNotCountTheMiddleTwice(
      ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(5, 5, 5), 1)).isEqualTo(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aRatioOfOneWithFourEqualValues(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(5, 5, 5, 5), 1)).isEqualTo(4);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void zerosFormTripletsWithAnyRatio(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(0, 0, 0), 5)).isEqualTo(1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aNegativeRatio(ToIntBiFunction<ArrayList<Integer>, Integer> triplets) {
    assertThat(triplets.applyAsInt(nums(1, -2, 4), -2)).isEqualTo(1);
  }
}
