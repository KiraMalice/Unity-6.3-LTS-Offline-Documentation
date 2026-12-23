---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-imagePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-imagePosition.html"
source_sha256: 1256bdaa4cfadb7397e26120d3dc5fee2e02e5ccf12b56c84e17a4a93cdbd8fb
---

# [GUIStyle](GUIStyle.md).imagePosition

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public ImagePosition imagePosition;
```

### Description

How image and text of the [GUIContent](GUIContent.md) is combined.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    // Prints how image and text is placed.
    void OnGUI()
    {
        Debug.Log(GUI.skin.button.imagePosition);
    }
}
```
