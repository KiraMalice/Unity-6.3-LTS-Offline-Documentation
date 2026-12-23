---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.RadiusHandle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.RadiusHandle.html"
source_sha256: efd83a131ce769fe7abbc7d9cdd34c187da85edaeebc11fc4d73175cf912074a
---

# [Handles](Handles.md).RadiusHandle

## Declaration

```csharp
public static float RadiusHandle(Quaternion rotation,
Vector3 position,
float radius,
bool handlesOnly);
```

## Declaration

```csharp
public static float RadiusHandle(Quaternion rotation,
Vector3 position,
float radius);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The orientation of the handle in 3D space. |
| position | The center of the handle in 3D space. |
| radius | Radius to modify. |
| handlesOnly | Whether to omit the circular outline of the radius and only draw the point handles. |

### Returns

**float**
The new value modified by the user's interaction with the handle. If the user has not moved the handle, it will return the same value as you passed into the function.  
  
**Note:** Use HandleUtility.GetHandleSize where you might want to have constant screen-sized handles.

### Description

Make a Scene view radius handle.

![](../../StaticFiles/ScriptRefImages/RadiusHandle.png)
  
*RadiusHandle on the Scene View.*

```csharp
// Name this script "EffectRadiusEditor"
using UnityEngine;
using UnityEditor;

[CustomEditor(typeof(EffectRadius))]
public class EffectRadiusEditor : Editor
{
    public void OnSceneGUI()
    {
        EffectRadius t = (target as EffectRadius);

        EditorGUI.BeginChangeCheck();
        float areaOfEffect = Handles.RadiusHandle(Quaternion.identity, t.transform.position, t.areaOfEffect);
        if (EditorGUI.EndChangeCheck())
        {
            Undo.RecordObject(target, "Changed Area Of Effect");
            t.areaOfEffect = areaOfEffect;
        }
    }
}
```

And the Script attached to this GameObject:

```csharp
// Name this script "EffectRadius"
using UnityEngine;
using System.Collections;

public class EffectRadius : MonoBehaviour
{
    public float areaOfEffect = 1;
}
```
