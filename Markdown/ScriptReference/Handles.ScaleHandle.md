---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.ScaleHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.ScaleHandle.html"
source_sha256: e926571b12046e4f62bd98d5841517decb92c98a7cdaef289c1045796f8a10b8
---

# [Handles](Handles.md).ScaleHandle

## Declaration

```csharp
public static Vector3 ScaleHandle(Vector3 scale,
Vector3 position,
Quaternion rotation,
float size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | Scale to modify. |
| position | The position of the handle. |
| rotation | The rotation of the handle. |
| size | Allows you to scale the size of the handle on-screen. |

### Returns

**Vector3**
The new value modified by the user's interaction with the handle. If the user has not moved the handle, it will return the same value as you passed into the function.

### Description

Make a Scene view scale handle.

This will behave like the built-in scale tool  
  
**Note:** Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) where you might want to have constant screen-sized handles.  
  
![](../../StaticFiles/ScriptRefImages/ScaleHandle.png)  
*Scale handle that will appear whenever you select the GameObject.*

```csharp
// Name this script "ScaleAtPointEditor"
using UnityEngine;
using UnityEditor;

[CustomEditor(typeof(ScaleAtPoint))]
[CanEditMultipleObjects]
public class ScaleAtPointEditor : Editor
{
    public void OnSceneGUI()
    {
        ScaleAtPoint t = (target as ScaleAtPoint);

        EditorGUI.BeginChangeCheck();
        Vector3 scale = Handles.ScaleHandle(t.scale, Vector3.zero, Quaternion.identity, 1);
        if (EditorGUI.EndChangeCheck())
        {
            Undo.RecordObject(target, "Scaled ScaleAt Point");
            t.scale = scale;
            t.Update();
        }
    }
}
```

And the script Attached to this GameObject:

```csharp
// Name this script "ScaleAtPoint"
using UnityEngine;
[ExecuteInEditMode]
public class ScaleAtPoint : MonoBehaviour
{
    public Vector3 scale = Vector3.one;
    public void Update()
    {
        transform.localScale = scale;
    }
}
```
