---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event.KeyboardEvent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event.KeyboardEvent.html"
source_sha256: 2bcb4e35d367cf3968456d2b499ccb47cad6707432a1ac76cf39c01e5544b17a
---

# [Event](Event.md).KeyboardEvent

## Declaration

```csharp
public static Event KeyboardEvent(string key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | A string representing keyboard keys and modifiers. |

### Returns

**Event**
A new Event with [EventType.KeyDown](EventType.KeyDown.md) and the requested [KeyCode](KeyCode.md) and optional EventModifier.

### Description

Create a keyboard event.

This is useful when you need to check if a certain key has been pressed - possibly with modifiers. The syntax for the key string is a key name
(same as in the Input Manager), optionally prefixed by any number of modifiers:   
& = Alternate, ^ = Control, % = Command/Windows key, # = Shift   
Examples: &f12 = Alternate + F12, "^[0]" = Control + keypad0 .  
  
  
See the [Input Manager](../Manual/class-InputManager.md) manual page for more information on key names.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Detects if the Enter key was pressed
    void OnGUI()
    {
        GUILayout.Label("Press Enter To Start Game");

        if (Event.current.Equals(Event.KeyboardEvent("[enter]")))
        {
            Application.LoadLevel(1);
        }

        if (Event.current.Equals(Event.KeyboardEvent("return")))
        {
 		Debug.Log("I said enter, not return - try the keypad");
        }
    }
}
```
