---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.CubeHandleCap.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.CubeHandleCap.html"
source_sha256: 6c8c714045da8df17b68c1eae76dbecd5aa2531448770ec74ac1da1439f07c6c
---

# [Handles](Handles.md).CubeHandleCap

## Declaration

```csharp
public static void CubeHandleCap(int controlID,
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

Draw a cube handle. Pass this into handle functions.

On [EventType.Layout](EventType.Layout.md) event, calculates handle distance to mouse and calls [HandleUtility.AddControl](HandleUtility.AddControl.md) accordingly.  
  
On [EventType.Repaint](EventType.Repaint.md) event, draws the handle shape.  
  
![](../../StaticFiles/ScriptRefImages/CubeCap.png)
*Cube Handle Cap in the Scene View.*  
  
Add the following script to your Assets folder as CubeExample.cs and add the CubeExample component to an object in the Scene.

```csharp
using UnityEngine;

public class CubeExample : MonoBehaviour {}
```

Add the following script to Assets/Editor as CubeExampleEditor.cs and select the object with the CubeExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(CubeExample))]
public class CubeExampleEditor : Editor
{
    float size = 1f;

    protected virtual void OnSceneGUI()
    {
        if (Event.current.type == EventType.Repaint)
        {
            Transform transform = ((CubeExample)target).transform;
            Handles.color = Handles.xAxisColor;
            Handles.CubeHandleCap(
                0,
                transform.position + new Vector3(3f, 0f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.right),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.yAxisColor;
            Handles.CubeHandleCap(
                0,
                transform.position + new Vector3(0f, 3f, 0f),
                transform.rotation * Quaternion.LookRotation(Vector3.up),
                size,
                EventType.Repaint
            );
            Handles.color = Handles.zAxisColor;
            Handles.CubeHandleCap(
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
