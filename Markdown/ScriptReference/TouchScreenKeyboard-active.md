---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-active.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-active.html"
source_sha256: dce96b115d1e61738377dd29580a0cff5d9d079db88da023b8ca9de02751b3ff
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).active

## Declaration

```csharp
public bool active;
```

### Description

Is the keyboard visible or sliding into the position on the screen?

Use this property to bring previously hidden keyboard back on the screen.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Hides the keyboard if the device is facing down
    // and resumes input if the device is facing up.

    TouchScreenKeyboard keyboard;

    void Update()
    {
        if (keyboard != null)
        {
            if (Input.deviceOrientation == DeviceOrientation.FaceDown)
                keyboard.active = false;
            if (Input.deviceOrientation == DeviceOrientation.FaceUp)
                keyboard.active = true;
        }
    }

    void OnGUI()
    {
        if (GUI.Button(new Rect(0, 10, 200, 32), "Open keyboard"))
            keyboard = TouchScreenKeyboard.Open("text");
    }
}
```
