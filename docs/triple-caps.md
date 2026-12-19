# Triple Caps

[Source](../mods/triple-caps.wh.cpp) · [Installation](../README.md#installation)

The mod runs in Explorer. It suppresses physical Caps Lock presses and sends a short key-down and key-up pair when it recognizes a sequence. F13 and F14 work as virtual keys even on a keyboard with only twelve function keys.

| Setting | Default | Accepted values |
| --- | --- | --- |
| Gap | 300 ms | 120–700 ms between release and the next press |
| Hold | 350 ms | 150–1000 ms |
| Single | 13 | 13–24 or 0 to disable |
| Double | 14 | 13–24 or 0 to disable |

Single and double taps wait for the gap to expire. The third release toggles Caps Lock immediately. A long hold or a left click while held cancels the sequence. Holding a key through auto-repeat counts as one press.

To bind F14, open a shortcut recorder, tap Caps Lock twice and wait for the gap to expire. The result is a pulse, so choose an action such as toggling a map. Some applications reject synthetic input.

VDD Focus listens for F13. Changing **Single** changes the key sent by this mod only. Without VDD Focus, the selected application decides how to handle F13. Disable Triple Caps to restore normal keyboard behavior.
