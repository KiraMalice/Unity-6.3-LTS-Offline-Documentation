---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.WorldToGUIPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.WorldToGUIPoint.html"
source_sha256: 0b9609a56b58728d06ba015cf2e22c519f1b98cd648d61eacfd47c1dedbbd765
---

# [HandleUtility](HandleUtility.md).WorldToGUIPoint

## Declaration

```csharp
public static Vector2 WorldToGUIPoint(Vector3 world);
```

### Parameters

| Parameter | Description |
| --- | --- |
| world | Point in world space. |

### Returns

**Vector2**
A Vector2 where the x and y values are the 2D GUI position of the world space point.

### Description

Convert a world space point to a 2D GUI position.

Uses the current camera to calculate the projection. Use this to place Editor GUI elements based on world positions.  
  
If the world point is outside the camera's frustum, `WorldToGUIPoint` returns x/y coordinates that might be outside the SceneView’s pixel rect.  
  
`WorldToGUIPoint` discards depth information. To also get the view-space depth of the point, use [WorldToGUIPointWithDepth](HandleUtility.WorldToGUIPointWithDepth.md), which returns the depth in the z component of a Vector3.  
  
Additional resources: [WorldToGUIPointWithDepth](HandleUtility.WorldToGUIPointWithDepth.md), [GUIPointToWorldRay](HandleUtility.GUIPointToWorldRay.md), [RaySnap](HandleUtility.RaySnap.md).
