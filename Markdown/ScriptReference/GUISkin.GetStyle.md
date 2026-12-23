---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUISkin.GetStyle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUISkin.GetStyle.html"
source_sha256: e1a8c9599326145fc8a292676c8c20e1913366242ed80bfa3d2a39c2e95ac556
---

# [GUISkin](GUISkin.md).GetStyle

[Switch to Manual](../Manual/class-GUISkin.md "Go to GUISkin Component in the Manual")

## Declaration

```csharp
public GUIStyle GetStyle(string styleName);
```

### Description

Get a named [GUIStyle](GUIStyle.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    bool b;

    void OnGUI()
    {
        b = GUILayout.Toggle(b, "A toggle button", GUI.skin.GetStyle("Button"));
    }
}
```
