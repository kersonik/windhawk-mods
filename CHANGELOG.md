# Changelog

## VDD Focus 0.9.4

- Cache multiple recognized taskbar buttons and use a deeper hover fallback.
- Wake taskbar scanning on mouse movement with a slower idle polling interval.
- Make per-click logging optional via VerboseLogs and distinguish explicit bypasses.
- Add taskbar cache and title matching tests.

## VDD Focus 0.9.3

- Added optional triple-click activation for protected windows and recognized taskbar buttons.
- The first two clicks are routed normally; the third uses the existing one-click bypass.
- Added tests for click timing, target matching, movement and cancellation.

## VDD Focus 0.9.2

- Added a five-second one-click focus exception on F13.
- Preserved the hold-and-click bypass with Triple Caps.

## Triple Caps 1.2.0

- Added configurable single and double tap outputs with F13 and F14 defaults.
- Kept the triple-tap Caps Lock toggle and cancellation on hold or left click.
