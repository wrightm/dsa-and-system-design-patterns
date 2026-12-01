package learn.challenges.longestchainofconsecutivenumbers;

import java.util.ArrayList;
import java.util.HashSet;
import java.util.Set;

public class LongestChainOfConsecutiveNumbers {
  public int longest_chain_of_consecutive_numbers(ArrayList<Integer> nums) {
    return chainStartsOnly(nums);
  }

  public int sorting(ArrayList<Integer> nums) {
    if (nums.size() < 2) {
      return nums.size();
    }

    nums.sort(null);

    int longestChain = 0;
    int currentChain = 1;
    for (int i = 0; i < nums.size() - 1; i++) {
      int currentNum = nums.get(i);
      int nextNum = nums.get(i + 1);

      if (currentNum == nextNum) {
        longestChain = Math.max(longestChain, currentChain);
        continue;
      }

      if (currentNum + 1 == nextNum) {
        currentChain += 1;
        longestChain = Math.max(longestChain, currentChain);
      } else {
        longestChain = Math.max(longestChain, currentChain);
        currentChain = 1;
      }
    }

    return longestChain;
  }

  public int bruteForce(ArrayList<Integer> nums) {
    if (nums.size() < 2) {
      return nums.size();
    }

    Set<Integer> hashNums = new HashSet<>(nums);

    int longestChain = 1;
    for (int i = 0; i < nums.size(); i++) {
      int currentNum = nums.get(i);

      int nextNeededNum = currentNum + 1;
      int currentChain = 1;
      while (hashNums.contains(nextNeededNum)) {
        currentChain++;
        nextNeededNum += 1;
      }

      longestChain = Math.max(longestChain, currentChain);
    }

    return longestChain;
  }

  public int chainStartsOnly(ArrayList<Integer> nums) {
    if (nums.size() < 2) {
      return nums.size();
    }

    Set<Integer> hashNums = new HashSet<>(nums);

    int longestChain = 1;
    for (int i = 0; i < nums.size(); i++) {
      int currentNum = nums.get(i);

      if (hashNums.contains(currentNum - 1)) {
        continue;
      }

      int nextNeededNum = currentNum + 1;
      int currentChain = 1;
      while (hashNums.contains(nextNeededNum)) {
        currentChain++;
        nextNeededNum += 1;
      }

      longestChain = Math.max(longestChain, currentChain);
    }

    return longestChain;
  }
}
