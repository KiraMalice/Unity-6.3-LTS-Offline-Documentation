---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToCube.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToCube.html"
source_sha256: 37da8c2cca648b68fe27619a9e120b6091a9447340377e6eb9136497258cf8d6
---

# [HandleUtility](HandleUtility.md).DistanceToCube

## Declaration

```csharp
public static float DistanceToCube(Vector3 position,
Quaternion rotation,
float size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the cube. |
| rotation | Rotation of the cube. |
| size | Size of the cube. |

### Returns

**float**
Distance from mouse to cube in pixels.

### Description

Returns the distance in pixels from the mouse pointer to a cube.

Calculates the screen space distance from the mouse pointer to a cube at given world
space `position` with the given `rotation` and `size`.  
  
Returns zero when mouse pointer is directly over the cube.  
  
Uses the current camera to determine the distance.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
}

// Displays cube in scene view, and distance from mouse
// to the cube.
[CustomEditor(typeof(ExampleScript))]
public class ExampleEditor : Editor
{
    public void OnSceneGUI()
    {
        var t = target as ExampleScript;
        var tr = t.transform;
        var position = tr.position;
        var rotation = tr.rotation;
        var size = 1.0f;
        // draw a cube in scene
        Handles.color = Color.yellow;
        Handles.CubeHandleCap(0, position, rotation, size, Event.current.type);
        // calculate distance from mouse to cube, and display it
        var distance = HandleUtility.DistanceToCube(position, rotation, size);
        GUI.color = Color.black;
        Handles.Label(position, distance.ToString("F0"));
        // make scene view repaint on mouse move
        if (Event.current.type == EventType.MouseMove)
            Event.current.Use();
    }
}
```

![](../../StaticFiles/ScriptRefImages/HandleUtilityDistanceToCube.png).  
  
Additional resources: [DistanceToCircle](HandleUtility.DistanceToCircle.md), [DistanceToCone](HandleUtility.DistanceToCone.md), [DistanceToLine](HandleUtility.DistanceToLine.md).
