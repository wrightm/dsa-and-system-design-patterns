package learn.ds.dynamicarray;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

import org.junit.jupiter.api.Test;

class GrowByOneArrayTest {

  @Test
  void testANewArrayInitialisation() {
    GrowByOneArray<Integer> array = new GrowByOneArray<>();

    assertThat(array.size()).isEqualTo(0);
    assertThat(array.getCopyCount()).isEqualTo(0);
  }

  @Test
  void testAddElementIncreasesSizeAndCopyCount() {
    GrowByOneArray<Integer> array = new GrowByOneArray<>();
    array.add(10);
    array.add(20);
    array.add(30);

    assertThat(array.size()).isEqualTo(3);
    assertThat(array.getCopyCount()).isEqualTo(3);
    assertThat(array.get(0)).isEqualTo(10);
    assertThat(array.get(1)).isEqualTo(20);
    assertThat(array.get(2)).isEqualTo(30);
  }

  @Test
  void testGetThrowsExceptionForInvalidIndex() {
    GrowByOneArray<Integer> array = new GrowByOneArray<>();
    array.add(10);

    assertThatThrownBy(() -> array.get(1)).isInstanceOf(IndexOutOfBoundsException.class);
    assertThatThrownBy(() -> array.get(-1)).isInstanceOf(IndexOutOfBoundsException.class);
  }

  @Test
  void testAddMultipleElements() {
    GrowByOneArray<Integer> array = new GrowByOneArray<>();
    for (int i = 0; i < 1000; i++) {
      array.add(i * 10);
    }
    assertThat(array.size()).isEqualTo(1000);
    assertThat(array.getCopyCount()).isEqualTo(499500);
  }
}
