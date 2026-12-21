# VDD Focus

[Source](../mods/vdd-focus.wh.cpp) · [Installation](../README.md#installation)

Keep the game on the primary display with its cursor unlocked. Place the other apps on a physical or virtual secondary display. This mod cannot release a mouse captured by a game.

## Choosing where to type

- Left-click the same spot in a protected window or on its recognized taskbar button three times. The first two clicks are routed as usual, and the third permits normal activation. Timing and tolerance follow the Windows double-click settings. Moving away, changing targets, or using another mouse button interrupts the sequence. Disable **TripleClick** in Settings if you prefer the original behavior.
- Hold Caps Lock while left-clicking to activate a window immediately. Without Triple Caps, Caps Lock also changes the normal uppercase state.
- With Triple Caps, tap once, wait for the tap interval, then click within five seconds. The next physical left click consumes the exception, including clicks on the primary display.
- Discord requires an explicit bypass for protected clicks. Other apps allow native edit fields and, by default, the I-beam cursor. Turn off **TextCursor** if selecting page text steals focus.
- F8 pauses routing with a low tone and resumes it with a high tone. Disable **Hotkey** to free F8. F13 remains reserved separately.

## Applications

The [source](../mods/vdd-focus.wh.cpp) lists 41 app groups including Discord, Spotify, Brave, ChatGPT, Steam, Task Manager, Epic Games Launcher, VS Code and OBS. These entries are candidates for routing. Compatibility varies by window type and privilege level. Adding a custom process in Windhawk does not add a taskbar alias.

Explorer intercepts physical left clicks and sends button messages to participating windows. Selected apps use window subclasses and temporary activation guards. Explorer also reads taskbar button information via UI Automation. It caches multiple recognized buttons asynchronously and checks the hovered element as a fallback. A cold or expired cache may still need a brief hover. The mod picks the first eligible secondary window in Z order and may briefly set it topmost to bring it forward. Unknown buttons, tray icons and Alt+Tab retain normal behavior.

## Troubleshooting

Detailed click and window logs are disabled by default; enable **VerboseLogs** for debugging.

| Symptom | Check |
| --- | --- |
| Clicks do nothing | Try Caps Lock + click. Some controls require physical input. |
| Taskbar changes focus | Enable **VerboseLogs** and Windhawk logging; look for `BAR pass` and `BAR scan`. Try the visible window directly. |
| Wrong window opens | Close extra windows of the same app or use the bypass. |
| Dragging or double-clicking fails | Pause with F8 for the operation. |
| Application becomes unstable | Disable the mod, restart the affected app and remove its executable from the inclusion list before retrying. |

The default list excludes Roblox Player. Avoid adding games, anti-cheat processes and privileged tools to custom inclusions. No anti-cheat compatibility is guaranteed.
