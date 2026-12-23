---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-border.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-border.html"
source_sha256: 78fed3979bdfe92f4c79f1c18b92ad0e0cad3b4872ff3ef61a57563ec6ce58cb
---

# [GUIStyle](GUIStyle.md).border

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public RectOffset border;
```

### Description

The borders of all background images.

This corresponds to the border settings for IMGUI elements. It only affects the rendering of the background image and has no effect on positioning.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the left, right, top and down values of the GUIStyle border

    RectOffset bdr;
    void OnGUI()
    {
        bdr = GUI.skin.button.border;
        Debug.Log("Left: " + bdr.left + " Right: " + bdr.right);
        Debug.Log("Top: " + bdr.top + " Bottom: " + bdr.bottom);
    }
}
```
