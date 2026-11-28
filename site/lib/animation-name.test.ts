import { describe, expect, it } from "vitest";
import { ANIMATION_ID, ANIMATION_IMAGE, isAnimationName, NAME_RULE } from "./animation-name";

describe("the animation name rule", () => {
  it.each(["put", "high-bits", "step-2", "0", "-"])("accepts %j", (name) => {
    expect(isAnimationName(name)).toBe(true);
  });

  it.each(["", "Put", "put_all", "put.all", "put all", "püt", "put/all", " put", "put\n"])("rejects %j", (name) => {
    expect(isAnimationName(name)).toBe(false);
  });

  it("says the rule in words and in its form", () => {
    expect(NAME_RULE).toBe("lowercase letters, digits and hyphens ([a-z0-9-]+)");
  });

  it("applies the same rule to each part of an id and captures the page", () => {
    expect(ANIMATION_ID.exec("data-structures/hashmap/put")?.[1]).toBe("data-structures/hashmap");
    for (const id of ["data-structures/put", "Data/hashmap/put", "a/b/Put", "a/B/put", "a/b/c/d", "x a/b/c", "a/b/c x"]) {
      expect(ANIMATION_ID.test(id)).toBe(false);
    }
  });

  it("finds the name in an image URL, with or without a folder or fragment", () => {
    expect(ANIMATION_IMAGE.exec("animations/put.svg")?.[1]).toBe("put");
    expect(ANIMATION_IMAGE.exec("../hashmap/animations/Put_All.svg#frame-2")?.[1]).toBe("Put_All");
    for (const url of ["animations/put.png", "my-animations/put.svg", "animations/a/put.svg", "animations/put.svgz"]) {
      expect(ANIMATION_IMAGE.exec(url)).toBeNull();
    }
  });
});
