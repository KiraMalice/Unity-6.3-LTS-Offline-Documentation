---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-textField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-textField.html"
source_sha256: 70d3a4581c84e07afff66f32edeef8742236271f4e767db8785c59d8c8dd0040
---

# [GUISkin](GUISkin.md).textField

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle textField;
```

### Description

Style used by default for [GUI.TextField](GUI.TextField.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the textField style of the current GUISkin

    GUIStyle style;
    string str = "A string...";

    void OnGUI()
    {
        GUI.skin.textField = style;
        str = GUILayout.TextField(str);
    }
}
```
