---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-normal.html"
source_sha256: 2bf33e83a0f80e59918344c0e0748a6ac23ec50b8624d02c0d48ee661c92de34
---

# [GUIStyle](GUIStyle.md).normal

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public GUIStyleState normal;
```

### Description

Rendering settings for when the component is displayed normally.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the text color that button is using.

    void OnGUI()
    {
        Debug.Log(GUI.skin.button.normal.textColor);
    }
}
```
