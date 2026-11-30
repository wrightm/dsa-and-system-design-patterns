package learn.challenges.shiftzerostotheend;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class ShiftZerosToTheEndTest {

  private static ArrayList<Integer> shifted(Integer... values) {
    ArrayList<Integer> nums = new ArrayList<>(List.of(values));
    ShiftZerosToTheEnd.shiftZerosToTheEnd(nums);
    return nums;
  }

  @Test
  void nothingToMove() {
    assertThat(shifted()).isEmpty();
    assertThat(shifted(0)).containsExactly(0);
    assertThat(shifted(6)).containsExactly(6);
  }

  @Test
  void noZerosComesBackUnchanged() {
    assertThat(shifted(5, 9, 2)).containsExactly(5, 9, 2);
  }

  @Test
  void allZeros() {
    assertThat(shifted(0, 0, 0)).containsExactly(0, 0, 0);
  }

  @Test
  void zerosAlreadyAtTheEnd() {
    assertThat(shifted(2, 2, 7, 0, 0)).containsExactly(2, 2, 7, 0, 0);
  }

  @Test
  void zerosAtTheStart() {
    assertThat(shifted(0, 0, 2, 2, 7)).containsExactly(2, 2, 7, 0, 0);
  }

  @Test
  void scatteredZerosKeepTheOrderOfTheRest() {
    assertThat(shifted(4, 0, 0, 7, 1, 0)).containsExactly(4, 7, 1, 0, 0, 0);
    assertThat(shifted(0, 3, 0, 3, 8, 3)).containsExactly(3, 3, 8, 3, 0, 0);
  }

  @Test
  void onlyZeroIsSpecial() {
    assertThat(shifted(-1, 0, -2)).containsExactly(-1, -2, 0);
  }
}
