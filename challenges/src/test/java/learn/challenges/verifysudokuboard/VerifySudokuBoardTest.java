package learn.challenges.verifysudokuboard;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.ArrayList;
import org.junit.jupiter.api.Test;

class VerifySudokuBoardTest {

  private static int[][] empty() {
    return new int[9][9];
  }

  /** A finished board: each row is the one above shifted by three, and by one more per band. */
  private static int[][] completed() {
    int[][] cells = new int[9][9];
    for (int r = 0; r < 9; r++) {
      for (int c = 0; c < 9; c++) {
        cells[r][c] = (r * 3 + r / 3 + c) % 9 + 1;
      }
    }
    return cells;
  }

  private static boolean valid(int[][] cells) {
    ArrayList<ArrayList<Integer>> board = new ArrayList<>();
    for (int[] row : cells) {
      ArrayList<Integer> values = new ArrayList<>();
      for (int value : row) {
        values.add(value);
      }
      board.add(values);
    }
    return new VerifySudokuBoard().verify_sudoku_board(board);
  }

  @Test
  void anEmptyBoardIsValid() {
    assertThat(valid(empty())).isTrue();
  }

  @Test
  void aCompletedBoardIsValid() {
    assertThat(valid(completed())).isTrue();
  }

  @Test
  void aRepeatInOneRowOnly() {
    int[][] cells = empty();
    cells[0][0] = 5;
    cells[0][8] = 5;
    assertThat(valid(cells)).isFalse();
  }

  @Test
  void aRepeatInOneColumnOnly() {
    int[][] cells = empty();
    cells[0][0] = 5;
    cells[8][0] = 5;
    assertThat(valid(cells)).isFalse();
  }

  @Test
  void aRepeatInOneBoxOnly() {
    int[][] cells = empty();
    cells[0][0] = 5;
    cells[1][1] = 5;
    assertThat(valid(cells)).isFalse();
  }

  @Test
  void aRepeatInTheLastBoxOnly() {
    int[][] cells = empty();
    cells[6][8] = 2;
    cells[8][6] = 2;
    assertThat(valid(cells)).isFalse();
  }

  @Test
  void theSameDigitInNeighbouringBoxesIsValid() {
    int[][] cells = empty();
    cells[2][2] = 5;
    cells[3][3] = 5;
    cells[1][5] = 5;
    assertThat(valid(cells)).isTrue();
  }

  @Test
  void aValidPartialBoard() {
    int[][] cells = completed();
    for (int i = 0; i < 9; i++) {
      cells[i][i] = 0;
      cells[i][8 - i] = 0;
    }
    assertThat(valid(cells)).isTrue();
  }

  @Test
  void oneWrongDigitInACompletedBoard() {
    int[][] cells = completed();
    cells[4][4] = cells[4][5];
    assertThat(valid(cells)).isFalse();
  }
}
