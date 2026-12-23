---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.CylinderHandleCap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.CylinderHandleCap.html"
source_sha256: 74081d8f3360d3d2c1956ccf8895c9d047ab81698655cd80faab5c3e17083345
---

# [Handles](Handles.md).CylinderHandleCap

## Declaration

```csharp
public static void CylinderHandleCap(int controlID,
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

Draw a cylinder handle. Pass this into handle functions.

On [EventType.Layout](EventType.Layout.md) event, calculates handle distance to mouse and calls [HandleUtility.AddControl](HandleUtility.AddControl.md) accordingly.  
  
On [EventType.Repaint](EventType.Repaint.md) event, draws the handle shape.  
  
![](../../StaticFiles/ScriptRefImages/CylinderCap.png)
*Cylinder Handle Cap in the Scene View.*  
  
Add the following script to your Assets folder as CylinderExample.cs and add the CylinderExample component to an object in a Scene.

```csharp
using UnityEngine;

public class CylinderExample : MonoBehaviour {}
```

Add the following script to Assets/Editor as CylinderExampleEditor.cs and select the object with the CylinderExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(CylinderExample))]
public class CylinderExampleEditor : Editor
{
    float size = 1f;

    protected virtual void OnSceneGUI()
    {
        if (Event.current.type == EventType.Repaint)
        {
            Transform transform = ((CylinderExample)target).transform;
            Handles.color = Handles.xAxisColor;
            Handles.CylinderHandleCap(
                0,
                transform.position + new Vector3(3f, 0f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.right),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.yAxisColor;
            Handles.CylinderHandleCap(
                0,
                transform.position + new Vector3(0f, 3f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.up),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.zAxisColor;
            Handles.CylinderHandleCap(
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
