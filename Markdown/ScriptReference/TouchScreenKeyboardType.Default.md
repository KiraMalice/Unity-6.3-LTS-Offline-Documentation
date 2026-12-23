---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TouchScreenKeyboardType.Default.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TouchScreenKeyboardType.Default.html"
source_sha256: 56e0b706120d0da450ceeafca825dd7abd875ba18645c788298fbd6e80c50f8f
---

# [TouchScreenKeyboardType](TouchScreenKeyboardType.md).Default

## Declaration

```csharp

```

### Description

The default keyboard layout of the target platform.

An iOS example is shown below:

```csharp
using UnityEngine;
using UnityEngine.iOS;

public class ExampleClass : MonoBehaviour
{
    private TouchScreenKeyboard keyboard;

    protected void OnGUI()
    {
        GUI.skin.button.fontSize = 36;
        if (GUILayout.Button("Keyboard"))
        {
            keyboard = TouchScreenKeyboard.Open("Hello", TouchScreenKeyboardType.Default);
        }
    }
}
```
