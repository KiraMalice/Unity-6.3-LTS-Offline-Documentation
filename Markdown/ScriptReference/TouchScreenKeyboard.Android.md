---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard.Android.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard.Android.html"
source_sha256: 438dc7111f6bc37bcbf2c7bce87f1a92aa667e86efac7f3139992eb208063ede
---

# Android

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Android specific on-screen keyboard settings.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public string inputText = "text";
    private TouchScreenKeyboard keyboard;
    // Updates button's text while user is typing
    void OnGUI()
    {
        if (GUI.Button(new Rect(0, 10, 200, 32), inputText))
            keyboard = TouchScreenKeyboard.Open(inputText);

        if (keyboard != null)
            inputText = keyboard.text;
    }
}
```
