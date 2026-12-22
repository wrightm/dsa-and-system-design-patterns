package learn.challenges.happynumber;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import java.util.stream.IntStream;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

class HappyNumberTest {

  private final HappyNumber happy = new HappyNumber();

  /** 1 is happy before any move: both pointers stay on 1. */
  @Test
  void oneIsHappy() {
    assertThat(happy.happy_number(1)).isTrue();
  }

  /** The worked example: 23 → 13 → 10 → 1. */
  @Test
  void twentyThreeIsHappy() {
    assertThat(happy.happy_number(23)).isTrue();
  }

  /** The worked example: 2 → 4 → 16 → 37 → 58 → 89 → 145 → 42 → 20 → 4, a loop without 1. */
  @Test
  void twoIsNotHappy() {
    assertThat(happy.happy_number(2)).isFalse();
  }

  /** A zero digit still counts: 100 → 1 + 0 + 0 = 1. */
  @Test
  void zeroDigitsAreRead() {
    assertThat(happy.happy_number(100)).isTrue();
  }

  @ParameterizedTest
  @ValueSource(ints = {7, 10, 13, 19, 28, 31, 32, 44, 49})
  void happyNumbers(int n) {
    assertThat(happy.happy_number(n)).isTrue();
  }

  @ParameterizedTest
  @ValueSource(ints = {2, 3, 4, 116, 999})
  void unhappyNumbers(int n) {
    assertThat(happy.happy_number(n)).isFalse();
  }

  /** Every happy number from 1 to 50, against the known list. */
  @Test
  void happyNumbersUpToFifty() {
    List<Integer> found = IntStream.rangeClosed(1, 50).filter(happy::happy_number).boxed().toList();
    assertThat(found).containsExactly(1, 7, 10, 13, 19, 23, 28, 31, 32, 44, 49);
  }

  /** The largest int still terminates: its digits square to a small number at once. */
  @Test
  void largestInt() {
    assertThat(happy.happy_number(Integer.MAX_VALUE)).isFalse();
  }
}
