---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIStyle-margin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIStyle-margin.html"
source_sha256: ef24496b7bb587e2d01ed9456c62ba1e01374d9435215e074f5c8a7a50ecc553
---

# [GUIStyle](GUIStyle.md).margin

[Switch to Manual](../Manual/class-GUIStyle.md "Go to GUIStyle Component in the Manual")

## Declaration

```csharp
public RectOffset margin;
```

### Description

The margins between elements rendered in this style and any other GUI elements.

This only has effect when using automatic layout (Additional resources: [GUILayout](GUILayout.md)).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Prints the left, right, top and down values of the GUIStyle margin

    RectOffset rctOff;

    void OnGUI()
    {
        rctOff = GUI.skin.button.margin;
        Debug.Log("Left: " + rctOff.left + " Right: " + rctOff.right);
        Debug.Log("Top: " + rctOff.top + " Bottom: " + rctOff.bottom);
    }
}
```
