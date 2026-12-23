---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-box.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-box.html"
source_sha256: 3e8d58d090c0b2eaefdb6329680afda2e997b41179f624bbd8d3739bfd071217
---

# [GUISkin](GUISkin.md).box

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle box;
```

### Description

Style used by default for [GUI.Box](GUI.Box.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the box style of the current GUISkin

    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.box = style;
        GUILayout.Box("This is a box.");
    }
}
```
