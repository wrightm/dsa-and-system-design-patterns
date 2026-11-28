// The one rule for naming an animation, shared by collect, the remark plugin, the player and the
// video script. An animation's id is `<module>/<slug>/<name>`, and every part follows it.

const NAME = "[a-z0-9-]+";
const WHOLE_NAME = new RegExp(`^${NAME}$`);

/** The rule in words, for error messages. */
export const NAME_RULE = `lowercase letters, digits and hyphens (${NAME})`;

/** Whether `name` follows the rule. */
export function isAnimationName(name: string): boolean {
  return WHOLE_NAME.test(name);
}

/** `<module>/<slug>/<name>`, capturing the page, `<module>/<slug>`. */
export const ANIMATION_ID = new RegExp(`^(${NAME}/${NAME})/${NAME}$`);

/**
 * An animation's still in Markdown, `animations/<name>.svg` with an optional `#fragment`, capturing
 * whatever is written as the name, so that collect can reject one that breaks the rule.
 */
export const ANIMATION_IMAGE = /^(?:.*\/)?animations\/([^/#]+)\.svg(?:#.*)?$/;
