---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.ScaleAroundPivot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.ScaleAroundPivot.html"
source_sha256: 1a9daeab616c3216cc8e6742bbc3966c16d0d87e09807ae8f244623b40105f26
---

# [GUIUtility](GUIUtility.md).ScaleAroundPivot

## Declaration

```csharp
public static void ScaleAroundPivot(Vector2 scale,
Vector2 pivotPoint);
```

### Description

Helper function to scale the GUI around a point.

Modifies [GUI.matrix](GUI-matrix.md) to scale all GUI elements around a `pivotPoint`.  
  
Additional resources: [GUI.matrix](GUI-matrix.md), [RotateAroundPivot](GUIUtility.RotateAroundPivot.md).

```csharp
using UnityEngine;
using System.Collections;

// Scale a button by 1.5 times each time is pressed.

public class ExampleClass : MonoBehaviour
{
    private Vector2 scale = new Vector2(1, 1);
    private Vector2 pivotPoint;

    void OnGUI()
    {
        pivotPoint = new Vector2(Screen.width / 2, Screen.height / 2);
        GUIUtility.ScaleAroundPivot(scale, pivotPoint);

        if (GUI.Button(new Rect(Screen.width / 2 - 25, Screen.height / 2 - 25, 50, 50), "Big!"))
        {
            scale += new Vector2(0.5F, 0.5F);
        }
    }
}
```
