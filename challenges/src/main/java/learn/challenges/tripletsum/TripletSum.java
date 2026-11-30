package learn.challenges.tripletsum;

import java.util.ArrayList;
import java.util.Collections;

public class TripletSum {
  public ArrayList<ArrayList<Integer>> triplet_sum(ArrayList<Integer> nums) {
    Collections.sort(nums);
    ArrayList<ArrayList<Integer>> triplets = new ArrayList<>();
    for (int i = 0; i < nums.size(); i++) {
      int target = nums.get(i);

      if (target > 0) {
        break;
      }

      if (i > 0 && target == nums.get(i - 1)) {
        continue;
      }

      int start = i + 1;
      int right = nums.size() - 1;
      ArrayList<ArrayList<Integer>> pairs = new ArrayList<>();
      while (start < right) {
        int startValue = nums.get(start);
        int rightValue = nums.get(right);
        int sum = startValue + rightValue;
        if (sum == -target) {
          ArrayList<Integer> pair = new ArrayList<>();
          pair.add(startValue);
          pair.add(rightValue);
          pairs.add(pair);
          start++;
        } else if (sum < -target) {
          start++;
        } else {
          right--;
        }
      }
      for (ArrayList<Integer> pair : pairs) {
        pair.add(0, target);
        if (!triplets.contains(pair)) {
          triplets.add(pair);
        }
      }
    }
    return triplets;
  }
}
