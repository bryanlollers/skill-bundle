# Widget Patterns Reference

Keyboard and ARIA behavior for common custom widgets, in any UI framework. Based on the W3C [ARIA Authoring Practices Guide (APG)](https://www.w3.org/WAI/ARIA/apg/patterns/), which has working examples and the widgets not listed here.

## Rules for every widget

- **Use the native element or the project's existing component library first.** `<dialog>`, `<select>`, `<details>` and `<input type="checkbox">` bring most of this behavior with them.
- **An ARIA role adds no behavior.** `role="tab"` promises arrow key support that you have to write. If you can't build the keyboard behavior, don't add the role.
- **Give every widget an accessible name,** from visible text, `<label>` or `aria-labelledby`. Use `aria-label` only when nothing visible names it.
- **Keep state attributes in sync** (`aria-expanded`, `aria-selected`, `aria-checked`), in the same update as the visual change.
- **Never leave focus on something that was hidden or removed.** Move it somewhere logical first.
- **In tabs, menus and listboxes, Tab enters and leaves the widget, and arrow keys move inside it.** Either give only the current item `tabindex="0"` and the rest `-1`, or keep focus on the container and point `aria-activedescendant` at the current item.

## Modal dialog

- **Roles:** `role="dialog"` with `aria-modal="true"`, named by its title through `aria-labelledby`.
- **Opening:** move focus inside. Usually that's the first focusable element, but use the title (`tabindex="-1"`) for long content, and the least destructive button for actions that can't be undone.
- **Keys:** Tab and Shift+Tab stay inside and wrap around. Escape closes it.
- **Closing:** return focus to the element that opened it, or to the next logical place if that's gone. Include a visible close or cancel button.
- **Trap:** `aria-modal` doesn't block anything by itself. The page behind must really be inert for everyone. `<dialog>` opened with `showModal()` does this, but `show()` or the `open` attribute doesn't.

## Tabs

- **Roles:** `tablist` (named) contains `tab`s, and each `tab` controls a `tabpanel`. The active tab has `aria-selected="true"` and the others `"false"`. Link them with `aria-controls` on the tab and `aria-labelledby` on the panel.
- **Keys:** Left and Right move between tabs and wrap around. A vertical list uses Up and Down, and needs `aria-orientation="vertical"`. Enter and Space activate a tab, if focus doesn't already.
- **Activation:** switch panels on focus only when the panel shows without a noticeable delay. Otherwise wait for Enter or Space.
- **Panel:** add `tabindex="0"` when it has no focusable content, or doesn't start with it.
- **Trap:** links that go to different pages are navigation, not tabs. Use `<nav>` with links.

## Combobox with a list

- **Roles:** `role="combobox"` on the input, with `aria-expanded`, and `aria-controls` pointing to a `listbox` of `option`s. Set `aria-autocomplete` to match how suggestions work.
- **Focus:** DOM focus stays on the input. `aria-activedescendant` points to the current option, which has `aria-selected="true"`. Clear it when the popup closes.
- **Keys:** Down moves into the list, Up and Down move through it, Enter accepts, and Escape closes the popup. Don't intercept normal text editing keys.
- **Tab order:** only the input is in it. The open button and the options aren't.
- **Trap:** scroll the current option into view yourself, because the browser doesn't do it for `aria-activedescendant`. Tell screen reader users when results change or there are none, using a status message.
- For a short fixed list, use `<select>`.

## Menu button

- **Roles:** a button with `aria-haspopup="menu"` and `aria-expanded`, opening a `menu` of `menuitem`s.
- **Keys:** Enter or Space opens the menu and focuses the first item. Up and Down move, Enter activates and closes, and Escape closes and returns focus to the button. Tab leaves and closes the menu.
- **Trap:** `menu` is for actions, like a desktop application's menu. For a dropdown of site links, use a disclosure with a plain list of links.

## Disclosure and accordion

- **Roles:** a `<button>` with `aria-expanded`. In an accordion, wrap each button in a heading of the right level, with nothing else inside the heading.
- **Keys:** Enter and Space toggle it. Everything stays in the normal Tab order.
- **Trap:** hide collapsed content with `hidden` or `display: none`. Content hidden only by height or opacity can still be reached by keyboard and screen reader.

## Switch

- **Roles:** `role="switch"` with `aria-checked`, on a `<button>` or a checkbox. A native checkbox uses its own checked state instead of `aria-checked`.
- **Keys:** Space toggles it. Enter is optional.
- **Trap:** the label must not change with the state. "Notifications, on" works, but a label that flips to "Turn off notifications" doesn't.

## Tooltip

- **Roles:** `role="tooltip"`, referenced from the trigger with `aria-describedby`. The APG marks this pattern as unfinished, so test it with a screen reader.
- **Behavior:** show it on keyboard focus as well as hover, close it with Escape, and keep it open while the pointer is over the trigger or the tooltip. It never takes focus.
- **Trap:** touch users may never see it, so don't put essential information there. If it needs links or buttons, use a non-modal dialog or a disclosure instead.

## Status messages and alerts

- **Roles:** `role="status"` for routine updates, such as "Saved" or a result count. `role="alert"` only for urgent messages. Neither moves focus.
- **Trap:** have the empty container on the page first, then insert the text. Screen readers don't announce an alert that was there when the page loaded.
- Don't make important messages disappear on a timer.

## Checks

- Do every action with the keyboard alone, and confirm focus is always visible and not covered by sticky headers.
- Listen with a screen reader: name, role and state should be announced, and state changes too. Support for ARIA varies by browser and screen reader, so test the combinations the project supports.
- Any action done by dragging also needs a way to do it with single clicks or taps.
