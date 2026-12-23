---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.FreeMoveHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.FreeMoveHandle.html"
source_sha256: 18d44f98f88dfcfe43f274d95fd65a15555bc62c50455c024c6f90b11349f098
---

# [Handles](Handles.md).FreeMoveHandle

## Declaration

```csharp
public static Vector3 FreeMoveHandle(Vector3 position,
float size,
Vector3 snap,
Handles.CapFunction capFunction);
```

## Declaration

```csharp
public static Vector3 FreeMoveHandle(int controlID,
Vector3 position,
float size,
Vector3 snap,
Handles.CapFunction capFunction);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| size | The size of the handle in the space of [Handles.matrix](Handles-matrix.md). Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) if you want a constant screen-space size. |
| snap | The snap increment on all axes. See [Handles.SnapValue](Handles.SnapValue.md). |
| capFunction | The function to call for doing the actual drawing. |
| controlID | The control ID for the handle. |

### Returns

**Vector3**
The new value modified by the user's interaction with the handle. If the user has not moved the handle, it will return the same value as you passed into the function.

### Description

Make an unconstrained movement handle.

This handle can move freely in all directions. Hold down Ctrl (Cmd on macOS) to snap to the grid (see [PositioningGameObjects](../Manual/PositioningGameObjects.md)). Hold Ctrl-Shift (Cmd-Shift on macOS) to snap the object to any Collider surface under the mouse pointer.  
  
![](../../StaticFiles/ScriptRefImages/FreeMoveHandle.png)  
*Free Move handle in the Scene View.*  
  
Add the following script to your Assets folder as FreeMoveHandleExample.cs and add the FreeMoveHandleExample component to an object in a Scene.

```csharp
using UnityEngine;

[ExecuteInEditMode]
public class FreeMoveHandleExample : MonoBehaviour
{
    public Vector3 targetPosition { get { return m_TargetPosition; } set { m_TargetPosition = value; } }
    [SerializeField]
    private Vector3 m_TargetPosition = new Vector3(1f, 0f, 2f);

    public virtual void Update()
    {
        transform.LookAt(m_TargetPosition);
    }
}
```

Add the following script to Assets/Editor as FreeMoveHandleExampleEditor.cs and select the object with the FreeMoveHandleExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(FreeMoveHandleExample)), CanEditMultipleObjects]
public class FreeMoveHandleExampleEditor : Editor
{
    protected virtual void OnSceneGUI()
    {
        FreeMoveHandleExample example = (FreeMoveHandleExample)target;

        float size = HandleUtility.GetHandleSize(example.targetPosition) * 0.5f;
        Vector3 snap = Vector3.one * 0.5f;

        EditorGUI.BeginChangeCheck();
        Vector3 newTargetPosition = Handles.FreeMoveHandle(example.targetPosition, size, snap, Handles.RectangleHandleCap);
        if (EditorGUI.EndChangeCheck())
        {
            Undo.RecordObject(example, "Change Look At Target Position");
            example.targetPosition = newTargetPosition;
            example.Update();
        }
    }
}
```
