---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DistanceMetric.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DistanceMetric.html"
source_sha256: 335b90a88411c10bb2f1aefa383c94cbae053b25ea7f2b394a95d4f952f90532
---

# DistanceMetric

enumeration

## Declaration

```csharp

```

### Description

Type of sorting to use while rendering.

By default, perspective cameras sort objects based on distance from camera position
to the object center; and orthographic cameras sort based on distance along the view direction.  
  
If you're making a 2D game with a perspective camera, you might want to use [DistanceMetric.Orthographic](Rendering.DistanceMetric.Orthographic.md)
sort mode so that objects are sorted based on distance along the camera's view direction.

### Properties

| Property | Description |
| --- | --- |
| [Perspective](Rendering.DistanceMetric.Perspective.md) | Perspective sorting mode. |
| [Orthographic](Rendering.DistanceMetric.Orthographic.md) | Orthographic sorting mode. |
| [CustomAxis](Rendering.DistanceMetric.CustomAxis.md) | Sort objects based on distance along a custom axis. |
