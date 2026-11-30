package learn.challenges.zerostriping;

import java.util.ArrayList;
import java.util.List;

class ZeroStriping {

  public static void zeroStriping(ArrayList<ArrayList<Integer>> matrix) {
    List<Boolean> zeroRows = new ArrayList<>();
    List<Boolean> zeroColumns = new ArrayList<>();

    for (int i = 0; i < matrix.size(); i++) {
      zeroRows.add(false);
    }

    for (int i = 0; matrix.size() > 0 && i < matrix.get(0).size(); i++) {
      zeroColumns.add(false);
    }

    for (int i = 0; i < matrix.size(); i++) {
      List<Integer> row = matrix.get(i);

      for (int j = 0; j < row.size(); j++) {
        Integer value = row.get(j);
        if (value.equals(0)) {
          zeroRows.set(i, true);
          zeroColumns.set(j, true);
        }
      }
    }

    for (int i = 0; i < matrix.size(); i++) {
      Boolean isZeroRow = zeroRows.get(i);
      List<Integer> row = matrix.get(i);
      for (int j = 0; j < row.size(); j++) {
        Boolean isZeroColumn = zeroColumns.get(j);

        if (isZeroRow || isZeroColumn) {
          row.set(j, 0);
        }
      }
    }
  }
}
