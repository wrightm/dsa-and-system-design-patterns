package learn.challenges.ispalindromevalid;

import static org.assertj.core.api.Assertions.assertThat;

import org.junit.jupiter.api.Test;

class IsPalindromeValidTest {

  private static Boolean valid(String s) {
    return new IsPalindromeValid().is_palindrome_valid(s);
  }

  @Test
  void anEmptyStringIsAPalindrome() {
    assertThat(valid("")).isTrue();
  }

  @Test
  void oneCharacterIsAPalindrome() {
    assertThat(valid("a")).isTrue();
  }

  @Test
  void twoCharacters() {
    assertThat(valid("aa")).isTrue();
    assertThat(valid("ab")).isFalse();
  }

  @Test
  void onlyPunctuationAndSpacesIsAPalindrome() {
    assertThat(valid(" ,.! ")).isTrue();
    assertThat(valid("?")).isTrue();
  }

  @Test
  void digitsCountAndSeparatorsDoNot() {
    assertThat(valid("1-2-1")).isTrue();
    assertThat(valid("12.21")).isTrue();
    assertThat(valid("12,3")).isFalse();
  }

  @Test
  void aSentenceWithPunctuation() {
    assertThat(valid("was it a car, or a cat i saw?")).isTrue();
    assertThat(valid("was it a car, or a dog i saw?")).isFalse();
  }

  @Test
  void lettersThenDigitsIsNotAPalindrome() {
    assertThat(valid("abc12")).isFalse();
  }

  @Test
  void punctuationAtBothEndsIsSkippedBeforeTheFirstCompare() {
    assertThat(valid("!!abba??")).isTrue();
    assertThat(valid("!!abca??")).isFalse();
  }

  @Test
  void oddLengthLeavesTheMiddleCharacterAlone() {
    assertThat(valid("abcba")).isTrue();
  }

  @Test
  void upperAndLowerCaseAreDifferentCharacters() {
    assertThat(valid("Aa")).isFalse();
  }
}
