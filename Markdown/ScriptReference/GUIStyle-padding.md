---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-padding.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-padding.html"
source_sha256: 9df1c58aaa9226e736f008f652165bf97569079bc87e94ddff852a1fd9f87dc6
---

# [GUIStyle](GUIStyle.md).padding

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public RectOffset padding;
```

### Description

Space from the edge of [GUIStyle](GUIStyle.md) to the start of the contents.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the left, right, top and down values of the GUIStyle overflow

    RectOffset rctOff;

    void OnGUI()
    {
        rctOff = GUI.skin.button.padding;
        Debug.Log("Left: " + rctOff.left + " Right: " + rctOff.right);
        Debug.Log("Top: " + rctOff.top + " Bottom: " + rctOff.bottom);
    }
}
```
