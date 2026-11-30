package learn.challenges.largestcontainer;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class LargestContainerTest {

  private static int largest(Integer... heights) {
    return new LargestContainer().largest_container(new ArrayList<>(List.of(heights)));
  }

  @Test
  void fewerThanTwoLinesHoldNothing() {
    assertThat(largest()).isZero();
    assertThat(largest(7)).isZero();
  }

  @Test
  void twoLinesAreTheSmallestContainer() {
    assertThat(largest(3, 9)).isEqualTo(3);
  }

  @Test
  void aZeroAtEachEndGivesWidthWithoutHeight() {
    assertThat(largest(0, 3, 4, 0)).isEqualTo(3);
  }

  @Test
  void allTheSameHeightUsesTheTwoEnds() {
    assertThat(largest(4, 4, 4, 4)).isEqualTo(12);
  }

  @Test
  void strictlyRising() {
    assertThat(largest(1, 2, 3, 4, 5)).isEqualTo(6);
  }

  @Test
  void strictlyFalling() {
    assertThat(largest(5, 4, 3, 2, 1)).isEqualTo(6);
  }

  @Test
  void theBestPairIsInTheMiddle() {
    assertThat(largest(1, 5, 2, 6, 3)).isEqualTo(10);
  }

  @Test
  void allZeros() {
    assertThat(largest(0, 0, 0)).isZero();
  }
}
