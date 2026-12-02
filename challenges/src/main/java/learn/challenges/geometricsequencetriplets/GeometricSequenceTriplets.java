package learn.challenges.geometricsequencetriplets;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.Map;

public class GeometricSequenceTriplets {
  public int geometric_sequence_triplets(ArrayList<Integer> nums, int r) {
    return optimisedFurther(nums, r);
  }

  public int optimisedFurther(ArrayList<Integer> nums, int r) {

    Map<Integer, Integer> rightValues = new HashMap<>();
    Map<Integer, Integer> leftValues = new HashMap<>();

    for (Integer num : nums) {
      rightValues.put(num, rightValues.getOrDefault(num, 0) + 1);
    }

    int count = 0;
    for (Integer num : nums) {
      int x = num;
      rightValues.put(num, rightValues.getOrDefault(num, 0) - 1);

      if (x % r == 0) {
        int x_r = x / r;
        int xr = x * r;
        count += leftValues.getOrDefault(x_r, 0) * rightValues.getOrDefault(xr, 0);
      }
      leftValues.put(num, leftValues.getOrDefault(num, 0) + 1);
    }

    return count;
  }

  public int optimised(ArrayList<Integer> nums, int r) {
    // x/r, x, x*r
    int count = 0;
    for (int i = 1; i < nums.size(); i++) {
      int x = nums.get(i);

      if (x % r != 0) {
        continue;
      }

      int x_r = x / r;
      int xr = x * r;

      int left = i - 1;
      int leftCount = 0;
      while (left >= 0) {
        int leftValue = nums.get(left);
        if (leftValue == x_r) {
          leftCount++;
        }
        left--;
      }

      int right = i + 1;
      int rightCount = 0;
      while (right < nums.size()) {
        int rightValue = nums.get(right);
        if (rightValue == xr) {
          rightCount++;
        }
        right++;
      }

      count += leftCount * rightCount;
    }

    return count;
  }

  public int bruteForce(ArrayList<Integer> nums, int r) {
    int tripletCount = 0;
    for (int i = 0; i < nums.size(); i++) {
      for (int j = i + 1; j < nums.size(); j++) {
        for (int k = j + 1; k < nums.size(); k++) {
          int x = nums.get(i);
          int y = nums.get(j);
          int z = nums.get(k);

          if (y == (x * r) && z == (y * r)) {
            tripletCount++;
          }
        }
      }
    }
    return tripletCount;
  }
}
