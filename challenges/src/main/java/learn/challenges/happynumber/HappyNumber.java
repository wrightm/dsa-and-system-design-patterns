package learn.challenges.happynumber;

public class HappyNumber {

  public boolean happy_number(int n) {
    int slow = n;
    int fast = n;
    while (true) {
      slow = getNextNumber(slow);
      fast = getNextNumber(getNextNumber(fast));

      if (fast == 1) {
        return true;
      }

      if (fast == slow) {
        return false;
      }
    }
  }

  private int getNextNumber(int n) {
    int nextNumber = 0;

    while (n > 0) {
      int digit = n % 10;
      n = n / 10;
      nextNumber += digit * digit;
    }
    return nextNumber;
  }
}
