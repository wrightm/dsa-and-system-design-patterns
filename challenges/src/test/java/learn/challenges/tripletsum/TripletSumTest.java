package learn.challenges.tripletsum;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class TripletSumTest {

  private static List<List<Integer>> triplets(Integer... values) {
    return new ArrayList<>(new TripletSum().triplet_sum(new ArrayList<>(List.of(values))));
  }

  @Test
  void tooFewValuesMakeNoTriplet() {
    assertThat(triplets()).isEmpty();
    assertThat(triplets(0)).isEmpty();
    assertThat(triplets(1, -1)).isEmpty();
  }

  @Test
  void threeZerosAreOneTriplet() {
    assertThat(triplets(0, 0, 0)).containsExactly(List.of(0, 0, 0));
  }

  @Test
  void threeValuesThatDoNotReachZero() {
    assertThat(triplets(1, -5, 2)).isEmpty();
  }

  @Test
  void manyCopiesOfTheSameThreeValuesGiveOneTriplet() {
    assertThat(triplets(1, 0, -1, 1, 0, -1)).containsExactly(List.of(-1, 0, 1));
  }

  @Test
  void manyZerosGiveOneTriplet() {
    assertThat(triplets(0, 0, 0, 0, 0)).containsExactly(List.of(0, 0, 0));
  }

  @Test
  void oneSmallestValueWithTwoDifferentPairs() {
    assertThat(triplets(-2, 0, 1, 1, 2, -1))
        .containsExactlyInAnyOrder(List.of(-2, 0, 2), List.of(-2, 1, 1), List.of(-1, 0, 1));
  }

  @Test
  void allPositiveFindsNothing() {
    assertThat(triplets(1, 2, 3)).isEmpty();
  }

  @Test
  void allNegativeFindsNothing() {
    assertThat(triplets(-3, -2, -1)).isEmpty();
  }

  @Test
  void theInputIsSortedInPlace() {
    ArrayList<Integer> nums = new ArrayList<>(List.of(3, -1, 2));
    new TripletSum().triplet_sum(nums);
    assertThat(nums).containsExactly(-1, 2, 3);
  }
}
