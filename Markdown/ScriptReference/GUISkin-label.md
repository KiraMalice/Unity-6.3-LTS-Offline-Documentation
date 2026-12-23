---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-label.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-label.html"
source_sha256: b42ab379968b17921c925facbe31a7ad3957e72e85bce4569530a99fbcbd5abe
---

# [GUISkin](GUISkin.md).label

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle label;
```

### Description

Style used by default for [GUI.Label](GUI.Label.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the label style of the current GUISkin
    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.label = style;
        GUILayout.Label("This is a label.");
    }
}
```
