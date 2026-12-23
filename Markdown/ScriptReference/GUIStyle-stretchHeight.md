---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-stretchHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-stretchHeight.html"
source_sha256: 90a85d4721362d04aa3e3391b387ffa97eda725f6a4150a04b9bfeece6c23645
---

# [GUIStyle](GUIStyle.md).stretchHeight

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public bool stretchHeight;
```

### Description

Can GUI elements of this style be stretched vertically for better layout?

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.stretchHeight = true;
    }
}
```
