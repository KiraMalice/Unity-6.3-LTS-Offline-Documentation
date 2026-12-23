---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-wordWrap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-wordWrap.html"
source_sha256: 434d3d7d65397c6e49133818e09bd0afc052a311a30ab9bcd591422c78ca1007
---

# [GUIStyle](GUIStyle.md).wordWrap

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public bool wordWrap;
```

### Description

Should the text be wordwrapped?

This will cause any text contrained to be wordwrapped to fit within the width of a control.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnGUI()
    {
        GUI.skin.button.wordWrap = true;
    }
}
```
