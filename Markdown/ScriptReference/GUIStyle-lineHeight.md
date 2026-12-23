---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-lineHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-lineHeight.html"
source_sha256: 7d1520d25c6bae715e4d45246db1c311d7c3df21d869cfabeec109b8cb950d91
---

# [GUIStyle](GUIStyle.md).lineHeight

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public float lineHeight;
```

### Description

The height of one line of text with this style, measured in pixels. (Read Only)

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the lineHeight value.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.lineHeight);
    }
}
```
