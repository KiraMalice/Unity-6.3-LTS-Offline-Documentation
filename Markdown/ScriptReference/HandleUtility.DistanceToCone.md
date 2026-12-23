---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DistanceToCone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DistanceToCone.html"
source_sha256: 24df8e24a0eab91a71c3e49af253974f0e9a1cf8c599a24e988ee9a15ce46ea7
---

# [HandleUtility](HandleUtility.md).DistanceToCone

## Declaration

```csharp
public static float DistanceToCone(Vector3 position,
Quaternion rotation,
float size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Position of the cone. |
| rotation | Rotation of the cone. |
| size | Size of the cone. |

### Returns

**float**
Distance from mouse to cone in pixels.

### Description

Returns the distance in pixels from the mouse pointer to a cone.

Calculates the screen space distance from the mouse pointer to a cone at given world
space `position` with the given `rotation` and `size`.  
  
Returns zero when mouse pointer is directly over the cone.  
  
Uses the current camera to determine the distance.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleScript : MonoBehaviour
{
}

// Displays cone in scene view, and distance from mouse
// to the cone.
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
        // draw a cone in scene
        Handles.color = Color.yellow;
        Handles.ConeHandleCap(0, position, rotation, size, Event.current.type);
        // calculate distance from mouse to cone, and display it
        var distance = HandleUtility.DistanceToCone(position, rotation, size);
        GUI.color = Color.black;
        Handles.Label(position, distance.ToString("F0"));
        // make scene view repaint on mouse move
        if (Event.current.type == EventType.MouseMove)
            Event.current.Use();
    }
}
```

![](../../StaticFiles/ScriptRefImages/HandleUtilityDistanceToCone.png).  
  
Additional resources: [DistanceToCircle](HandleUtility.DistanceToCircle.md), [DistanceToCube](HandleUtility.DistanceToCube.md), [DistanceToLine](HandleUtility.DistanceToLine.md).
