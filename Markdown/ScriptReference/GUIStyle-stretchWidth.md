---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-stretchWidth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-stretchWidth.html"
source_sha256: d233b0b4e350b51414249b8fc968a482de70681fb1b86b88502235e10d11393e
---

# [GUIStyle](GUIStyle.md).stretchWidth

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public bool stretchWidth;
```

### Description

Can GUI elements of this style be stretched horizontally for better layouting?

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.stretchWidth = true;
    }
}
```
