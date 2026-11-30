package learn.challenges.nextlexicographicalsequence;

public class NextLexicographicalSequence {
  public static String next_lexicographical_sequence(String s) {
    char[] characters = s.toCharArray();

    int pivotPoint = characters.length - 2;
    while (pivotPoint >= 0 && characters[pivotPoint] >= characters[pivotPoint + 1]) {
      pivotPoint--;
    }

    if (pivotPoint == -1) {
      char[] rev = reverse(characters, 0, characters.length - 1);
      return new String(rev);
    }

    int rightmostSuccessor = characters.length - 1;
    while (characters[rightmostSuccessor] <= characters[pivotPoint]) {
      rightmostSuccessor--;
    }

    char temp = characters[rightmostSuccessor];
    characters[rightmostSuccessor] = characters[pivotPoint];
    characters[pivotPoint] = temp;

    reverse(characters, pivotPoint + 1, characters.length - 1);
    return new String(characters);
  }

  private static char[] reverse(char[] chars, int left, int right) {
    while (left < right) {
      char temp = chars[right];
      chars[right] = chars[left];
      chars[left] = temp;
      left++;
      right--;
    }
    return chars;
  }
}
