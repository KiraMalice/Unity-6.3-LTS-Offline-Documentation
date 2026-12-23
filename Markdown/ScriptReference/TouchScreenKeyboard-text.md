---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboard-text.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboard-text.html"
source_sha256: 666615b48f03e775954baa472e62d0c743efa64069b94938a1374bf9b28dbaa0
---

# [TouchScreenKeyboard](TouchScreenKeyboard.md).text

## Declaration

```csharp
public string text;
```

### Description

Returns the text displayed by the input field of the keyboard.

This value can be accessed at any moment, even if user has not yet finished input process.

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
