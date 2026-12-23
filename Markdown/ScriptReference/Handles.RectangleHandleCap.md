---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.RectangleHandleCap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.RectangleHandleCap.html"
source_sha256: c7e37657b37b38011a81473d80e4a8356899d80afc1bf57425f3c105f723b3b9
---

# [Handles](Handles.md).RectangleHandleCap

## Declaration

```csharp
public static void RectangleHandleCap(int controlID,
Vector3 position,
Quaternion rotation,
float size,
EventType eventType);
```

## Declaration

```csharp
public static void RectangleHandleCap(int controlID,
Vector3 position,
Quaternion rotation,
Vector2 size,
EventType eventType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| controlID | The control ID for the handle. |
| position | The position of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| rotation | The rotation of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| size | The size of the handle in the space of [Handles.matrix](Handles-matrix.md). Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) if you want a constant screen-space size. |
| eventType | Event type for the handle to act upon. By design it handles [EventType.Layout](EventType.Layout.md) and [EventType.Repaint](EventType.Repaint.md) events. |

### Description

Draw a rectangle handle. Pass this into handle functions.

On [EventType.Layout](EventType.Layout.md) event, calculates handle distance to mouse and calls [HandleUtility.AddControl](HandleUtility.AddControl.md) accordingly.  
  
On [EventType.Repaint](EventType.Repaint.md) event, draws the handle shape.  
  
![](../../StaticFiles/ScriptRefImages/RectangleCap.png)
*Rectangle Handle Cap in the Scene View.*  
  
Add the following script to your Assets folder as RectangleExample.cs and add the RectangleExample component to an object in a Scene.

```csharp
using UnityEngine;

public class RectangleExample : MonoBehaviour {}
```

Add the following script to Assets/Editor as RectangleExampleEditor.cs and select the object with the RectangleExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(RectangleExample))]
public class RectangleExampleEditor : Editor
{
    float size = 1f;

    protected virtual void OnSceneGUI()
    {
        if (Event.current.type == EventType.Repaint)
        {
            Transform transform = ((RectangleExample)target).transform;
            Handles.color = Handles.xAxisColor;
            Handles.RectangleHandleCap(
                0,
                transform.position + new Vector3(3f, 0f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.right),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.yAxisColor;
            Handles.RectangleHandleCap(
                0,
                transform.position + new Vector3(0f, 3f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.up),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.zAxisColor;
            Handles.RectangleHandleCap(
                0,
                transform.position + new Vector3(0f, 0f, 3f),
                transform.rotation * Quaternion.LookRotation(Vector3.forward),
                size,
                EventType.Repaint
            );
        }
    }
}
```
