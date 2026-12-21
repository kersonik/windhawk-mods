# Windhawk Mods

![Windows 11](https://img.shields.io/badge/Windows-11-0078D4) ![C++](https://img.shields.io/badge/C%2B%2B-17-00599C) [![License](https://img.shields.io/badge/license-MIT-29835c)](LICENSE)

Two experimental [Windhawk](https://windhawk.net/) mods for Windows 11. Keep moving in a game while you skip a song on your second monitor, then tap Caps Lock once when you want to type in Discord.

| Mod | Version | What it does |
| --- | --- | --- |
| [VDD Focus](docs/vdd-focus.md) | [0.9.4](mods/vdd-focus.wh.cpp) | Routes left clicks to selected secondary windows while trying to keep keyboard focus on the primary display. |
| [Triple Caps](docs/triple-caps.md) | [1.2.0](mods/triple-caps.wh.cpp) | Maps one, two and three Caps Lock taps to F13, F14 and Caps Lock. |

## Installation

1. Install Windhawk on the Windows PC that runs the apps. For a virtual display streamed through Moonlight, install on the host.
2. Open [VDD Focus source](mods/vdd-focus.wh.cpp) or [Triple Caps source](mods/triple-caps.wh.cpp). Copy the complete raw file, including the first metadata line.
3. In Windhawk, choose **Create a New Mod**, replace the template, then compile and enable the mod.
4. Repeat for the other file if you want both. When upgrading, replace the source in the existing local mod. Save your work and close affected apps before recompiling.

## Default controls

| Input | Result with both mods enabled |
| --- | --- |
| Left click on a supported secondary window | Interact while keeping keyboard focus where possible |
| Triple left click on the same protected window or recognized taskbar button | Allow normal activation on the third click |
| Hold Caps Lock and left click | Allow normal activation immediately |
| Tap Caps Lock once | After 300 ms, F13 allows the next left click to activate a window within five seconds |
| Tap twice | Send one F14 press for an app or game binding |
| Tap three times | Toggle uppercase typing |
| F8 | Pause or resume VDD Focus |

## Try it

Focus Notepad on the primary display. Click Play in Spotify on the second display, then type a few letters. If they appear in Notepad, routing worked. Triple-click the same spot in Discord, or hold Caps Lock and click, to move the keyboard there.

**Limitations.** Some apps ignore posted clicks, take focus themselves or reject simulated keys. Taskbar recognition is experimental. Keep a way to disable the mods and test with unsaved work closed. See the [focus guide](docs/vdd-focus.md) and [tap settings](docs/triple-caps.md) for details.

## Development

Run `python tests/check.py` with Python 3, g++ and the ziglang 0.14.1 Python package. CI tests tap timing, triple-click recognition, taskbar cache expiry and app matching, then compiles Windows x64 objects using Windows headers and minimal Windhawk declarations. Confirm linking and input behavior in Windhawk on Windows.

[Changelog](CHANGELOG.md) · [MIT license](LICENSE)
