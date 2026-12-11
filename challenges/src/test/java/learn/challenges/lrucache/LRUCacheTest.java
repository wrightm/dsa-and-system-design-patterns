package learn.challenges.lrucache;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Random;
import java.util.function.IntFunction;
import java.util.stream.Stream;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.MethodSource;

class LRUCacheTest {

  /** What every version offers, so one set of cases runs against each. */
  interface Cache {
    int get(int key);

    void put(int key, int value);
  }

  /** The list of keys that is scanned, then the map of nodes in a doubly linked list. */
  static Stream<IntFunction<Cache>> versions() {
    return Stream.of(
        capacity -> {
          LRUCacheScan cache = new LRUCacheScan(capacity);
          return new Cache() {
            @Override
            public int get(int key) {
              return cache.get(key);
            }

            @Override
            public void put(int key, int value) {
              cache.put(key, value);
            }
          };
        },
        capacity -> {
          LRUCache cache = new LRUCache(capacity);
          return new Cache() {
            @Override
            public int get(int key) {
              return cache.get(key);
            }

            @Override
            public void put(int key, int value) {
              cache.put(key, value);
            }
          };
        });
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aKeyThatWasNeverPutIsMinusOne(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    assertThat(cache.get(1)).isEqualTo(-1);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aValueThatWasPutIsReadBack(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    cache.put(1, 10);
    cache.put(2, 20);
    assertThat(cache.get(1)).isEqualTo(10);
    assertThat(cache.get(2)).isEqualTo(20);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void overCapacityTheKeyPutFirstGoes(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    cache.put(1, 10);
    cache.put(2, 20);
    cache.put(3, 30);
    assertThat(cache.get(1)).isEqualTo(-1);
    assertThat(cache.get(2)).isEqualTo(20);
    assertThat(cache.get(3)).isEqualTo(30);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aGetCountsAsAUse(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    cache.put(1, 10);
    cache.put(2, 20);
    cache.get(1);
    cache.put(3, 30);
    assertThat(cache.get(2)).isEqualTo(-1);
    assertThat(cache.get(1)).isEqualTo(10);
    assertThat(cache.get(3)).isEqualTo(30);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anUpdateCountsAsAUseAndChangesTheValue(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    cache.put(1, 10);
    cache.put(2, 20);
    cache.put(1, 11);
    cache.put(3, 30);
    assertThat(cache.get(2)).isEqualTo(-1);
    assertThat(cache.get(1)).isEqualTo(11);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void anUpdateAtFullCapacityThrowsNothingOut(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    cache.put(1, 10);
    cache.put(2, 20);
    cache.put(2, 21);
    assertThat(cache.get(1)).isEqualTo(10);
    assertThat(cache.get(2)).isEqualTo(21);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aGetOfAMissingKeyIsNotAUse(IntFunction<Cache> version) {
    Cache cache = version.apply(2);
    cache.put(1, 10);
    cache.put(2, 20);
    cache.get(9);
    cache.put(3, 30);
    assertThat(cache.get(1)).isEqualTo(-1);
    assertThat(cache.get(2)).isEqualTo(20);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aCapacityOfOneHoldsOnlyTheLastKey(IntFunction<Cache> version) {
    Cache cache = version.apply(1);
    cache.put(1, 10);
    cache.put(2, 20);
    assertThat(cache.get(1)).isEqualTo(-1);
    assertThat(cache.get(2)).isEqualTo(20);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void aKeyEqualToAPositionInTheOrderIsNotMistakenForOne(IntFunction<Cache> version) {
    Cache cache = version.apply(3);
    cache.put(5, 50);
    cache.put(0, 100);
    cache.put(7, 70);
    cache.get(0);
    cache.put(8, 80);
    assertThat(cache.get(5)).isEqualTo(-1);
    assertThat(cache.get(0)).isEqualTo(100);
    assertThat(cache.get(7)).isEqualTo(70);
  }

  @ParameterizedTest
  @MethodSource("versions")
  void itAgreesWithTheJdksAccessOrderedMapOverRandomOperations(IntFunction<Cache> version) {
    Random random = new Random(15);
    for (int capacity = 1; capacity <= 5; capacity++) {
      int limit = capacity;
      Cache cache = version.apply(capacity);
      Map<Integer, Integer> reference =
          new LinkedHashMap<>(16, 0.75f, true) {
            @Override
            protected boolean removeEldestEntry(Map.Entry<Integer, Integer> eldest) {
              return size() > limit;
            }
          };
      for (int step = 0; step < 2_000; step++) {
        int key = random.nextInt(8);
        if (random.nextBoolean()) {
          int value = random.nextInt(1_000);
          cache.put(key, value);
          reference.put(key, value);
        } else {
          Integer expected = reference.get(key);
          assertThat(cache.get(key))
              .as("capacity %d, step %d, get(%d)", capacity, step, key)
              .isEqualTo(expected == null ? -1 : expected);
        }
      }
    }
  }
}
