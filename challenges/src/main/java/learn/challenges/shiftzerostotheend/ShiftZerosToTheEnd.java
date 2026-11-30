package learn.challenges.shiftzerostotheend;

import java.util.ArrayList;

class ShiftZerosToTheEnd {
  public static void shiftZerosToTheEnd(ArrayList<Integer> nums) {
    // Write your code here
    shiftZerosToTheEndNaive(nums);
    // shiftNonZerosToTheStart(nums);
  }

  private static void shiftZerosToTheEndNaive(ArrayList<Integer> nums) {
    ArrayList<Integer> shift = new ArrayList<>();

    for (Integer num : nums) {
      if (num != 0) {
        shift.add(num);
      }
    }

    while (shift.size() < nums.size()) {
      shift.add(0);
    }

    for (int i = 0; i < nums.size(); i++) {
      nums.set(i, shift.get(i));
    }
  }

  private static void shiftNonZerosToTheStart(ArrayList<Integer> nums) {
    int left = 0;
    int right = 0;

    while (left < right) {
      int leftValue = nums.get(left);
      int rightValue = nums.get(right);

      if (rightValue == 0) {
        right++;
      } else {
        nums.set(left, rightValue);
        nums.set(right, leftValue);
        left++;
        right++;
      }
    }
  }
}
