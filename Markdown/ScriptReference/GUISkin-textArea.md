---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-textArea.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-textArea.html"
source_sha256: a8d199478d60880c6d30515af950bab706d3c69c3f47ce80fdc257af60a13b91
---

# [GUISkin](GUISkin.md).textArea

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle textArea;
```

### Description

Style used by default for [GUI.TextArea](GUI.TextArea.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the textArea style of the current GUISkin

    GUIStyle style;
    string str = "A string...\nWith two lines.";

    void OnGUI()
    {
        GUI.skin.textArea = style;
        str = GUILayout.TextArea(str);
    }
}
```
