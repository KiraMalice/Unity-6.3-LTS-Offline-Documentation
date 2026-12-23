---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.SphereHandleCap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.SphereHandleCap.html"
source_sha256: 1f62121d544b82ff6be0dc69de09c3e703e364b5c52fcbc1c8fc41b346e3fd33
---

# [Handles](Handles.md).SphereHandleCap

## Declaration

```csharp
public static void SphereHandleCap(int controlID,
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
| eventType | Event type for the handle to act upon. By design it handles [EventType.Layout](EventType.Layout.md) and [EventType.Repaint](EventType.Repaint.md) events. |
| size | The size of the handle in the space of [Handles.matrix](Handles-matrix.md). Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) if you want a constant screen-space size. |

### Description

Draw a sphere handle. Pass this into handle functions.

On [EventType.Layout](EventType.Layout.md) event, calculates handle distance to mouse and calls [HandleUtility.AddControl](HandleUtility.AddControl.md) accordingly.  
  
On [EventType.Repaint](EventType.Repaint.md) event, draws the handle shape.  
  
![](../../StaticFiles/ScriptRefImages/SphereCap.png)
*Sphere Handle Cap in the Scene View.*  
  
Add the following script to your Assets folder as SphereExample.cs and add the SphereExample component to an object in a Scene.

```csharp
using UnityEngine;

public class SphereExample : MonoBehaviour {}
```

Add the following script to Assets/Editor as SphereExampleEditor.cs and select the object with the SphereExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(SphereExample))]
public class SphereExampleEditor : Editor
{
    float size = 1f;

    protected virtual void OnSceneGUI()
    {
        if (Event.current.type == EventType.Repaint)
        {
            Transform transform = ((SphereExample)target).transform;
            Handles.color = Handles.xAxisColor;
            Handles.SphereHandleCap(
                0,
                transform.position + new Vector3(3f, 0f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.right),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.yAxisColor;
            Handles.SphereHandleCap(
                0,
                transform.position + new Vector3(0f, 3f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.up),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.zAxisColor;
            Handles.SphereHandleCap(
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
