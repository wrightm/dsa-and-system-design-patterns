package learn.challenges.pairsumunsorted;

import java.util.ArrayList;
import java.util.HashMap;

public class PairSumUnsorted {
  public ArrayList<Integer> pair_sum_unsorted(ArrayList<Integer> nums, int target) {
    //
    return hashMapReturn(nums, target);
  }

  private static ArrayList<Integer> bruteForce(ArrayList<Integer> nums, int target) {

    for (int i = 0; i < nums.size(); i++) {
      for (int j = i + 1; j < nums.size(); j++) {
        int iValue = nums.get(i);
        int jValue = nums.get(j);
        if (target == (iValue + jValue)) {
          ArrayList<Integer> sets = new ArrayList<>();
          sets.add(i);
          sets.add(j);
          return sets;
        }
      }
    }
    return new ArrayList<>();
  }

  private static ArrayList<Integer> sortFirst(ArrayList<Integer> nums, int target) {
    ArrayList<Integer> indexes = new ArrayList<>();

    for (int i = 0; i < nums.size(); i++) {
      indexes.add(i);
    }

    indexes.sort((a, b) -> Integer.compare(nums.get(a), nums.get(b)));

    int left = 0;
    int right = indexes.size() - 1;

    while (left < right) {
      int leftValue = indexes.get(left);
      int rightValue = indexes.get(right);
      int total = nums.get(leftValue) + nums.get(rightValue);

      if (total < target) {
        left++;
      } else if (total > target) {
        right--;
      } else {
        ArrayList<Integer> set = new ArrayList<>();
        set.add(Math.min(leftValue, rightValue));
        set.add(Math.max(leftValue, rightValue));
        return set;
      }
    }
    return new ArrayList<>();
  }

  private static ArrayList<Integer> hashMapReturn(ArrayList<Integer> nums, int target) {

    HashMap<Integer, Integer> missingValue = new HashMap<>();
    for (int i = 0; i < nums.size(); i++) {
      int x = nums.get(i);
      int y = target - x;
      if (missingValue.containsKey(y)) {
        ArrayList<Integer> set = new ArrayList<>();
        set.add(missingValue.get(y));
        set.add(i);
        return set;
      }
      missingValue.put(x, i);
    }

    return new ArrayList<>();
  }
}
