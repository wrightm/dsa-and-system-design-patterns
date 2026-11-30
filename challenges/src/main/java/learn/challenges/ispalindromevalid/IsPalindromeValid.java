package learn.challenges.ispalindromevalid;

class IsPalindromeValid {
  public Boolean is_palindrome_valid(String s) {
    int left = 0;
    int right = s.length() - 1;

    while (left < right) {
      char leftValue = s.charAt(left);
      char rightValue = s.charAt(right);

      if (!Character.isLetterOrDigit(leftValue)) {
        left++;
        continue;
      }

      if (!Character.isLetterOrDigit(rightValue)) {
        right--;
        continue;
      }

      if (leftValue != rightValue) {
        return false;
      }
      left++;
      right--;
    }
    return true;
  }
}
