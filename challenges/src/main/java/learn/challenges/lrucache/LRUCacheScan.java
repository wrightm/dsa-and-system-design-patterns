package learn.challenges.lrucache;

import java.util.HashMap;
import java.util.LinkedList;
import java.util.Map;

class LRUCacheScan {
  private LinkedList<Integer> keysLastUsed = new LinkedList<>();
  private Map<Integer, Integer> keyValues = new HashMap<>();

  private Integer capacity;

  public LRUCacheScan(Integer capacity) {
    this.capacity = capacity;
  }

  public Integer get(Integer key) {
    if (!keyValues.containsKey(key)) {
      return -1;
    }

    Integer value = keyValues.get(key);

    keysLastUsed.remove(key);
    keysLastUsed.addLast(key);

    return value;
  }

  public void put(Integer key, Integer value) {
    if (keyValues.containsKey(key)) {
      keyValues.put(key, value);
      keysLastUsed.remove(key);
      keysLastUsed.addLast(key);
    } else {
      if (keyValues.size() == capacity) {
        Integer first = keysLastUsed.removeFirst();
        keyValues.remove(first);

        keyValues.put(key, value);
        keysLastUsed.addLast(key);
      } else {
        keyValues.put(key, value);
        keysLastUsed.addLast(key);
      }
    }
    return;
  }
}
