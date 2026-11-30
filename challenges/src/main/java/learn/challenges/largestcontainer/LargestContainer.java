package learn.challenges.largestcontainer;

import java.util.ArrayList;

public class LargestContainer {
  public int largest_container(ArrayList<Integer> heights) {
    // Write your code here
    return innerPointers(heights);
  }

  private int bruteForce(ArrayList<Integer> heights) {
    int n = heights.size();
    int maxArea = 0;
    for (int i = 0; i < n; i++) {
      for (int j = i + 1; j < n; j++) {
        int iy = heights.get(i);
        int jy = heights.get(j);
        int area = Math.min(iy, jy) * (j - i);
        maxArea = Math.max(maxArea, area);
      }
    }
    return maxArea;
  }

  private int innerPointers(ArrayList<Integer> heights) {
    int left = 0;
    int right = heights.size() - 1;
    int maxArea = 0;
    while (left < right) {
      int leftValue = heights.get(left);
      int rightValue = heights.get(right);
      int area = Math.min(leftValue, rightValue) * (right - left);
      maxArea = Math.max(area, maxArea);

      if (leftValue < rightValue) {
        left++;
      } else if (leftValue > rightValue) {
        right--;
      } else {
        left++;
        right--;
      }
    }
    return maxArea;
  }
}
