---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CameraEditorUtils.GetFrustumPlaneAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CameraEditorUtils.GetFrustumPlaneAt.html"
source_sha256: 142e9a8bef43eb82486ec1034c2b894eb43ede577390c06be9df082399b6661f
---

# [CameraEditorUtils](CameraEditorUtils.md).GetFrustumPlaneAt

## Declaration

```csharp
public static void GetFrustumPlaneAt(Matrix4x4 clipToWorld,
Vector3 viewPosition,
float distance,
Vector3[] points);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clipToWorld | Clip space to world space matrix. |
| viewPosition | View position in world space. |
| distance | Distance from the view position of the plane. |
| points | Calculated points. (A minimum size of 4 elements is required). |

### Description

Calculate the points of the frustrum plane facing the viewer at a specific distance.  
  
The points array will be filled with the calculated points in the following order: left bottom, left top, right top and right bottom.
