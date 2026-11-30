package learn.challenges.verifysudokuboard;

import java.util.ArrayList;
import java.util.HashSet;

public class VerifySudokuBoard {

  @SuppressWarnings({"rawtypes", "unchecked"})
  public boolean verify_sudoku_board(ArrayList<ArrayList<Integer>> board) {
    // Write your code here
    ArrayList<HashSet<Integer>> verifiedRows = new ArrayList<>();
    ArrayList<HashSet<Integer>> verifiedColumns = new ArrayList<>();
    HashSet<Integer>[][] verifiedMatrices = new HashSet[3][3];

    for (int i = 0; i < 3; i++) {
      for (int j = 0; j < 3; j++) {
        verifiedMatrices[i][j] = new HashSet<>();
      }
    }

    for (int i = 0; i < 9; i++) {
      verifiedRows.add(new HashSet<>());
      verifiedColumns.add(new HashSet<>());
    }

    for (int i = 0; i < board.size(); i++) {
      ArrayList<Integer> row = board.get(i);
      HashSet<Integer> verifiedRow = verifiedRows.get(i);
      for (int j = 0; j < row.size(); j++) {
        Integer matrixValue = row.get(j);
        if (matrixValue == 0) {
          continue;
        }

        // verified Rows
        if (verifiedRow.contains(matrixValue)) {
          return false;
        } else {
          verifiedRow.add(matrixValue);
        }

        // verified Columns
        HashSet<Integer> verifiedColumn = verifiedColumns.get(j);
        if (verifiedColumn.contains(matrixValue)) {
          return false;
        } else {
          verifiedColumn.add(matrixValue);
        }

        // verify submatrice
        int x = i / 3;
        int y = j / 3;
        if (verifiedMatrices[x][y].contains(matrixValue)) {
          return false;
        } else {
          verifiedMatrices[x][y].add(matrixValue);
        }
      }
    }
    return true;
  }
}
