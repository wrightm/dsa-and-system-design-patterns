package learn.challenges.nextlexicographicalsequence;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

class NextLexicographicalSequenceTest {

  private static String next(String s) {
    return NextLexicographicalSequence.next_lexicographical_sequence(s);
  }

  @Test
  void oneLetterIsItsOwnNext() {
    assertThat(next("a")).isEqualTo("a");
  }

  @Test
  void twoLetters() {
    assertThat(next("ab")).isEqualTo("ba");
    assertThat(next("ba")).isEqualTo("ab");
  }

  @Test
  void allTheSameLetterHasNoPivot() {
    assertThat(next("aaaa")).isEqualTo("aaaa");
  }

  @Test
  void theLargestArrangementWrapsToTheSmallest() {
    assertThat(next("cba")).isEqualTo("abc");
    assertThat(next("ccba")).isEqualTo("abcc");
  }

  @Test
  void fullyAscendingSwapsTheLastTwo() {
    assertThat(next("abc")).isEqualTo("acb");
  }

  @Test
  void aPivotInTheMiddle() {
    assertThat(next("abdc")).isEqualTo("acbd");
  }

  @Test
  void repeatedLettersAroundThePivot() {
    assertThat(next("abcc")).isEqualTo("acbc");
    assertThat(next("bcaa")).isEqualTo("caab");
  }

  @Test
  void everyArrangementOfThreeLettersInOrder() {
    String[] order = {"abc", "acb", "bac", "bca", "cab", "cba", "abc"};
    for (int i = 0; i + 1 < order.length; i++) {
      assertThat(next(order[i])).isEqualTo(order[i + 1]);
    }
  }
}
