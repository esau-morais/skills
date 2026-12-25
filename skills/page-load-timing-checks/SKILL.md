---
name: page-load-timing-checks
description: Runs a visual pre-launch check on a live web page, timing
  late-appearing elements from screen recordings across first load, reload,
  saved state, themes, languages and phone/desktop widths. Use when checking a
  page for layout faults, flashes, or elements that show after the page does.
---

## Procedure

1. **Get the target.** Require a page address and a short description of what changed. If the address is missing, ask for it. Do not guess URLs.

2. **Set the scope.** Stay on the public site. Do not sign in with a personal account, submit forms, create or delete anything, post, or edit code. List signed-in screens as unchecked.

3. **Build the matrix.** Cover: first load, reload, and a saved-state run; light and dark themes; each supported language; phone width (test down to 320 px) and desktop width. Hover states and text wrapping count too.

4. **Check for late elements, not just movement.** Layout-shift measurements miss elements that appear late without moving anything. For each element that could appear late (icons, images, 3D or animated content), record a screen recording and step through it frame by frame. Time the gap from the page becoming visible to the element being clearly visible. Run each case at least 3 times and report the range.

5. **Run saved-state variants.** Test with and without cached or saved state, and with a long gap since the last visit. A saved value can hide the bug, so a pass without it does not clear the page.

6. **Check the release itself.** After a deploy, open the page in a new tab during the rollout. Watch for a loading state that never ends. A missing new file can be cached as "not found" by a CDN, so note the response code and wait before re-testing.

7. **Classify each fault.** Mark it "blocks launch" (broken, unreadable, clearly wrong, or a stuck page) or "can wait" (cosmetic, nothing breaks). Do not raise taste or polish items as faults; at most, list them in one short "after launch" line.

## Pitfalls

- **Do not pass a late-element check on layout-shift data alone:** shift metrics ignore elements that appear without moving anything.
- **Do not reuse one saved state across tests:** a saved picture or setting shows the page working when a first visit would not.
- **Do not treat a resized desktop window as a phone:** the viewport differs in touch and rendering, so mark it as untested on real devices.
- **Do not claim a fix works from one run:** timing varies, so repeat before reporting a pass.
- **Do not infer cause from code alone without saying so:** label guesses as guesses.

## Output

Return one of PASS, FAIL or BLOCKED. For each fault give: address, width, theme, language, steps, expected result, actual result, classification, and a screenshot or recording reference. Then list what was not tested. Never pass a check that was not run.

## Routing

Send findings to the agent that owns code changes. Ask the user only before actions that send, post, delete, spend, or change live content they have not already approved. Decide small, reversible checks yourself and keep going.
