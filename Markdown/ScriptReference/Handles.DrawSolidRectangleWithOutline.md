---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawSolidRectangleWithOutline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawSolidRectangleWithOutline.html"
source_sha256: 550dd9e714c6a629418a005611c3aeb057aca67e6c0738b51de17d9bb94df2dc
---

# [Handles](Handles.md).DrawSolidRectangleWithOutline

## Declaration

```csharp
public static void DrawSolidRectangleWithOutline(Vector3[] verts,
Color faceColor,
Color outlineColor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| verts | The 4 vertices of the rectangle in world coordinates. |
| faceColor | The color of the rectangle's face. |
| outlineColor | The outline color of the rectangle. |

### Description

Draw a solid outlined rectangle in 3D space.

![](../../StaticFiles/ScriptRefImages/DrawSolidRectangle.png)
  
*Solid rectangle with a black outline in the Scene View.*

```csharp
// Create a semi transparent rectangle that lets you modify
// the "range" that resides in "SolidRectangleExample.cs"

using UnityEngine;
using UnityEditor;

[CustomEditor(typeof(SolidRectangleExample))]
public class DrawSolidRectangle : Editor
{
    void OnSceneGUI()
    {
        SolidRectangleExample t = target as SolidRectangleExample;
        Vector3 pos = t.transform.position;

        Vector3[] verts = new Vector3[]
        {
            new Vector3(pos.x - t.range, pos.y, pos.z - t.range),
            new Vector3(pos.x - t.range, pos.y, pos.z + t.range),
            new Vector3(pos.x + t.range, pos.y, pos.z + t.range),
            new Vector3(pos.x + t.range, pos.y, pos.z - t.range)
        };

        Handles.DrawSolidRectangleWithOutline(verts, new Color(0.5f, 0.5f, 0.5f, 0.1f), new Color(0, 0, 0, 1));

        foreach (Vector3 posCube in verts)
        {
            t.range = Handles.ScaleValueHandle(t.range,
                posCube,
                Quaternion.identity,
                1.0f,
                Handles.CubeHandleCap,
                1.0f);
        }
    }
}
```

And the script attached to this Handle:

```csharp
using UnityEngine;

public class SolidRectangleExample : MonoBehaviour
{
    public float range = 5.0f;
}
```
