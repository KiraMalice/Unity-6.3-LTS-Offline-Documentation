---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.RotationHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.RotationHandle.html"
source_sha256: f8bae7a833d0cf1e4b94c03535eba987b170d19cb3245d5ebbae4faa15fe49ed
---

# [Handles](Handles.md).RotationHandle

## Declaration

```csharp
public static Quaternion RotationHandle(Quaternion rotation,
Vector3 position);
```

## Declaration

```csharp
public static Quaternion RotationHandle(Handles.RotationHandleIds ids,
Quaternion rotation,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The orientation of the handle in 3D space. |
| position | The center of the handle in 3D space. |
| ids | The control IDs of the handles. Use RotationHandleIds.default. |

### Returns

**Quaternion**
The new rotation value modified by the user's interaction with the handle. If the user has not moved the handle, it will return the same value as you passed into the function.

### Description

Make a Scene view rotation handle.

This will behave like the built-in rotation tool in Unity.
**Note:** Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) where you might want to have constant screen-sized handles.  
  
![](../../StaticFiles/ScriptRefImages/RotationHandle.png)  
*Rotate the attached object from the Rotation Handle.*

```csharp
// Name this script "RotateAtPointEditor"
using UnityEngine;
using UnityEditor;

[CustomEditor(typeof(RotateAtPoint))]
[CanEditMultipleObjects]
public class RotateAtPointEditor : Editor
{
    public void OnSceneGUI()
    {
        RotateAtPoint t = (target as RotateAtPoint);

        EditorGUI.BeginChangeCheck();
        Quaternion rot = Handles.RotationHandle(t.rot, Vector3.zero);
        if (EditorGUI.EndChangeCheck())
        {
            Undo.RecordObject(target, "Rotated RotateAt Point");
            t.rot = rot;
            t.Update();
        }
    }
}
```

And the script attached to this GameObject:

```csharp
// Name this script "RotateAtPoint"
using UnityEngine;

[ExecuteInEditMode]
public class RotateAtPoint : MonoBehaviour
{
    public Quaternion rot = Quaternion.identity;
    public void Update()
    {
        transform.rotation = rot;
    }
}
```
