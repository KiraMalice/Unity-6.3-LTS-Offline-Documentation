---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.RotateAroundPivot.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.RotateAroundPivot.html"
source_sha256: b3104af11efb6a93b8562524465de6baa484583300d5621bc88b62e9fd62cb34
---

# [GUIUtility](GUIUtility.md).RotateAroundPivot

## Declaration

```csharp
public static void RotateAroundPivot(float angle,
Vector2 pivotPoint);
```

### Description

Helper function to rotate the GUI around a point.

Modifies [GUI.matrix](GUI-matrix.md) to rotate all GUI elements `angle` degrees around `pivotPoint`.  
  
Additional resources: [GUI.matrix](GUI-matrix.md), [ScaleAroundPivot](GUIUtility.ScaleAroundPivot.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Rotate a button 10 degrees clockwise when pressed.

    float rotAngle = 0;
    Vector2 pivotPoint;

    void OnGUI()
    {
        pivotPoint = new Vector2(Screen.width / 2, Screen.height / 2);
        GUIUtility.RotateAroundPivot(rotAngle, pivotPoint);
        if (GUI.Button(new Rect(Screen.width / 2 - 25, Screen.height / 2 - 25, 50, 50), "Rotate"))
        {
            rotAngle += 10;
        }
    }
}
```
