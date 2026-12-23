---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-overflow.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-overflow.html"
source_sha256: f74ae404f846362e8e5f8f0cd08b28802411aaa3aaea5a461874d1a05a1893e3
---

# [GUIStyle](GUIStyle.md).overflow

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public RectOffset overflow;
```

### Description

Extra space to be added to the background image.

This is used if your image has a drop shadow and you want to extend the background image beyond the rectangles specified for gui elements that use this style.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the left, right, top and down values of the GUIStyle overflow

    RectOffset rctOff;

    void OnGUI()
    {
        rctOff = GUI.skin.button.overflow;
        Debug.Log("Left: " + rctOff.left + " Right: " + rctOff.right);
        Debug.Log("Top: " + rctOff.top + " Bottom: " + rctOff.bottom);
    }
}
```
