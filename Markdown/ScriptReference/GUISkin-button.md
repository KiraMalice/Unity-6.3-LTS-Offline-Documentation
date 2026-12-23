---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-button.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-button.html"
source_sha256: ee396254a6c55b31d1087cb8cf1786135f6b04173b61a333f6290d8cdc09075c
---

# [GUISkin](GUISkin.md).button

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle button;
```

### Description

Style used by default for [GUI.Button](GUI.Button.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the button style of the current GUISkin

    GUIStyle style;

    void OnGUI()
    {
        GUI.skin.box = style;
        GUILayout.Button("This is a button.");
    }
}
```
