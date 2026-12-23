---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.ArrowHandleCap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.ArrowHandleCap.html"
source_sha256: 8d8f56701630acb3fa3fbe2321e808f0f479b82b2f2faf077096467363cbb144
---

# [Handles](Handles.md).ArrowHandleCap

## Declaration

```csharp
public static void ArrowHandleCap(int controlID,
Vector3 position,
Quaternion rotation,
float size,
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

Draw an arrow like those used by the move tool.

On [EventType.Layout](EventType.Layout.md) event, calculates handle distance to mouse and calls [HandleUtility.AddControl](HandleUtility.AddControl.md) accordingly.  
  
On [EventType.Repaint](EventType.Repaint.md) event, draws the handle shape.  
  
![](../../StaticFiles/ScriptRefImages/ArrowCap.png)
*Arrow Handle Cap in the Scene View.*  
  
Add the following script to your Assets folder as ArrowExample.cs and add the ArrowExample component to an object in a Scene.

```csharp
using UnityEngine;

public class ArrowExample : MonoBehaviour {}
```

Add the following script to Assets/Editor as ArrowExampleEditor.cs and select the object with the ArrowExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(ArrowExample))]
public class ArrowExampleEditor : Editor
{
    float size = 1f;

    protected virtual void OnSceneGUI()
    {
        if (Event.current.type == EventType.Repaint)
        {
            Transform transform = ((ArrowExample)target).transform;
            Handles.color = Handles.xAxisColor;
            Handles.ArrowHandleCap(
                0,
                transform.position + new Vector3(3f, 0f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.right),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.yAxisColor;
            Handles.ArrowHandleCap(
                0,
                transform.position + new Vector3(0f, 3f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.up),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.zAxisColor;
            Handles.ArrowHandleCap(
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
