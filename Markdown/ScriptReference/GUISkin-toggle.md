---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin-toggle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin-toggle.html"
source_sha256: b583dd88ac154c1f55b24c77cef32e9fc1329338c9ceddd0af474189a7d87375
---

# [GUISkin](GUISkin.md).toggle

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle toggle;
```

### Description

Style used by default for [GUI.Toggle](GUI.Toggle.md) controls.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Modifies only the toggle style of the current GUISkin

    GUIStyle style;
    public bool val = false;

    void OnGUI()
    {
        GUI.skin.toggle = style;
        val = GUILayout.Toggle(val, "A Toggle control");
    }
}
```
