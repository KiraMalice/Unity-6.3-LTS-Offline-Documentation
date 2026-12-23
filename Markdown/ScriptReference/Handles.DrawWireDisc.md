---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawWireDisc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawWireDisc.html"
source_sha256: 944e10b72e43ae5aedfa73ed274134e4ed49bbc62259adbf9d9c1d6744ba9ff2
---

# [Handles](Handles.md).DrawWireDisc

## Declaration

```csharp
public static void DrawWireDisc(Vector3 center,
Vector3 normal,
float radius,
float thickness = 0.0f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| center | The center of the disc in world space. |
| normal | The normal of the disc in world space. |
| radius | The radius of the disc in world space units. |
| thickness | Line thickness in UI points (zero thickness draws single-pixel line). |

### Description

Draws the outline of a flat disc in 3D space.

The [Handles.color](Handles-color.md) and [Handles.matrix](Handles-matrix.md) properties colorize and additionally transform the disc position. Unity ignores `DrawWireDisc` (that is, nothing happens) when the current GUI event type is not [EventType.Repaint](EventType.Repaint.md).  
  
![](../../StaticFiles/ScriptRefImages/DrawWireDisc.png)  
*Wire Disc in the Scene View.*

```csharp
using UnityEngine;
using UnityEditor;

// draw a red circle around the scene cube
[CustomEditor(typeof(CubeExample))]
public class CubeEditor : Editor
{
    void OnSceneGUI()
    {
        CubeExample cubeExample = (CubeExample)target;

        Handles.color = Color.red;
        Handles.DrawWireDisc(cubeExample.transform.position, new Vector3(0, 1, 0), cubeExample.circleSize);
    }
}
```

The cube:

```csharp
using UnityEngine;

public class CubeExample : MonoBehaviour
{
    public float circleSize = 3.0f;
}
```

You can use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) to calculate a suitable size for a manipulator handle.  
  
Disc line `thickness` can be optionally set. Zero thickness draws a one-pixel line. Larger thickness values express line thickness in UI points. For example, a thickness of 1.0 could be two pixels wide on screen if the display zoom is 200% (see [EditorGUIUtility.pixelsPerPoint](EditorGUIUtility-pixelsPerPoint.md)).  
  
![](../../StaticFiles/ScriptRefImages/HandlesDrawWireDiscThickness.png)  
*Discs of varying thickness.*

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
}

// Displays circles of various thickness in the scene view
[CustomEditor(typeof(ExampleScript))]
public class ExampleEditor : Editor
{
    public void OnSceneGUI()
    {
        var t = target as ExampleScript;
        var tr = t.transform;
        var position = tr.position;
        Handles.color = Color.yellow;
        for (int i = 0; i < 10; ++i)
        {
            Handles.DrawWireDisc(position + Vector3.right * i, Vector3.forward, 2, i);
        }
    }
}
```

Additional resources: [Handles.lineThickness](Handles-lineThickness.md), [Handles.DrawLine](Handles.DrawLine.md), [Handles.DrawSolidDisc](Handles.DrawSolidDisc.md), [Handles.DrawWireArc](Handles.DrawWireArc.md).
