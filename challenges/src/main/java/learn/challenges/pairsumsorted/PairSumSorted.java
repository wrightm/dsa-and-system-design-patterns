package learn.challenges.pairsumsorted;

import java.util.ArrayList;

public class PairSumSorted {
  public ArrayList<Integer> pair_sum_sorted(ArrayList<Integer> nums, int target) {
    return inwardTwoPointer(nums, target);
  }

  public ArrayList<Integer> bruteForce(ArrayList<Integer> nums, int target) {
    int n = nums.size();
    ArrayList<Integer> matched = new ArrayList<>();
    for (int i = 0; i < n; i++) {
      for (int j = i + 1; j < n; j++) {
        int iValue = nums.get(i);
        int jValue = nums.get(j);
        if (iValue + jValue == target) {
          matched.add(i);
          matched.add(j);
          return matched;
        }
      }
    }
    return matched;
  }

  public ArrayList<Integer> inwardTwoPointer(ArrayList<Integer> nums, int target) {
    int i = 0;
    int j = nums.size() - 1;
    ArrayList<Integer> matched = new ArrayList<>();
    while (i < j) {
      int iValue = nums.get(i);
      int jValue = nums.get(j);
      int total = iValue + jValue;
      if (total == target) {
        matched.add(i);
        matched.add(j);
        return matched;
      } else if (total < target) {
        i++;
      } else {
        j--;
      }
    }
    return matched;
  }
}
