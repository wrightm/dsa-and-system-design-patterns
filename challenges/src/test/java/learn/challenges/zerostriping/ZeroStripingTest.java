package learn.challenges.zerostriping;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import java.util.List;
import org.junit.jupiter.api.Test;

class ZeroStripingTest {

  private static List<List<Integer>> striped(int[][] cells) {
    ArrayList<ArrayList<Integer>> matrix = new ArrayList<>();
    for (int[] row : cells) {
      ArrayList<Integer> values = new ArrayList<>();
      for (int value : row) {
        values.add(value);
      }
      matrix.add(values);
    }
    ZeroStriping.zeroStriping(matrix);
    return new ArrayList<>(matrix);
  }

  private static List<List<Integer>> rows(int[][] cells) {
    List<List<Integer>> rows = new ArrayList<>();
    for (int[] row : cells) {
      List<Integer> values = new ArrayList<>();
      for (int value : row) {
        values.add(value);
      }
      rows.add(values);
    }
    return rows;
  }

  private static void assertStriped(int[][] before, int[][] after) {
    assertThat(striped(before)).isEqualTo(rows(after));
  }

  @Test
  void anEmptyMatrixIsLeftAlone() {
    assertStriped(new int[][] {}, new int[][] {});
  }

  @Test
  void noZerosIsUnchanged() {
    assertStriped(new int[][] {{1, 2}, {3, 4}}, new int[][] {{1, 2}, {3, 4}});
  }

  @Test
  void oneCell() {
    assertStriped(new int[][] {{0}}, new int[][] {{0}});
    assertStriped(new int[][] {{8}}, new int[][] {{8}});
  }

  @Test
  void aSingleRowAndASingleColumn() {
    assertStriped(new int[][] {{1, 0, 3}}, new int[][] {{0, 0, 0}});
    assertStriped(new int[][] {{1}, {0}, {3}}, new int[][] {{0}, {0}, {0}});
  }

  @Test
  void oneZeroInTheMiddleMakesACross() {
    assertStriped(
        new int[][] {{1, 2, 3}, {4, 0, 6}, {7, 8, 9}},
        new int[][] {{1, 0, 3}, {0, 0, 0}, {7, 0, 9}});
  }

  @Test
  void aZeroInTheFirstRowOnly() {
    assertStriped(
        new int[][] {{1, 0, 3}, {4, 5, 6}, {7, 8, 9}},
        new int[][] {{0, 0, 0}, {4, 0, 6}, {7, 0, 9}});
  }

  @Test
  void aZeroInTheFirstColumnOnly() {
    assertStriped(
        new int[][] {{1, 2, 3}, {0, 5, 6}, {7, 8, 9}},
        new int[][] {{0, 2, 3}, {0, 0, 0}, {0, 8, 9}});
  }

  @Test
  void aZeroAtTheTopLeftCorner() {
    assertStriped(
        new int[][] {{0, 2, 3}, {4, 5, 6}, {7, 8, 9}},
        new int[][] {{0, 0, 0}, {0, 5, 6}, {0, 8, 9}});
  }

  @Test
  void twoZerosSharingARow() {
    assertStriped(
        new int[][] {{1, 2, 3}, {0, 5, 0}, {7, 8, 9}},
        new int[][] {{0, 2, 0}, {0, 0, 0}, {0, 8, 0}});
  }

  @Test
  void allZeros() {
    assertStriped(new int[][] {{0, 0}, {0, 0}}, new int[][] {{0, 0}, {0, 0}});
  }

  @Test
  void aMatrixThatIsNotSquare() {
    assertStriped(
        new int[][] {{1, 2, 3, 4}, {5, 6, 0, 8}}, new int[][] {{1, 2, 0, 4}, {0, 0, 0, 0}});
  }
}
