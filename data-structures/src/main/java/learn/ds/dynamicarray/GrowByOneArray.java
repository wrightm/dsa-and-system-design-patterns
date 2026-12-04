package learn.ds.dynamicarray;

public class GrowByOneArray<T> {
  private Object[] array;
  private int copyCount = 0;

  public GrowByOneArray() {
    array = new Object[0];
  }

  public void add(T value) {
    Object[] newArray = new Object[array.length + 1];
    for (int i = 0; i < array.length; i++) {
      newArray[i] = array[i];
      copyCount++;
    }
    newArray[array.length] = value;
    array = newArray;
  }

  @SuppressWarnings("unchecked")
  public T get(int index) {
    if (index < 0 || index >= array.length) {
      throw new IndexOutOfBoundsException("Index: " + index + ", Size: " + array.length);
    }
    return (T) array[index];
  }

  public int size() {
    return array.length;
  }

  public int getCopyCount() {
    return copyCount;
  }
}
