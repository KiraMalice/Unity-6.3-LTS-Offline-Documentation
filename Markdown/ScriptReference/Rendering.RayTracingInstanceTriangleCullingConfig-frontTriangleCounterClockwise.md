---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceTriangleCullingConfig-frontTriangleCounterClockwise.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceTriangleCullingConfig-frontTriangleCounterClockwise.html"
source_sha256: 1aec1dd012d65d3989b1d996ecffe8258f6a0192883969a947086b979277e43d
---

# [RayTracingInstanceTriangleCullingConfig](Rendering.RayTracingInstanceTriangleCullingConfig.md).frontTriangleCounterClockwise

## Declaration

```csharp
public bool frontTriangleCounterClockwise;
```

### Description

This property reverses front and back facings triangles, which is useful if for example, the application’s natural winding order differs from the default.

By default, a triangle is front facing if its vertices appear clockwise from the ray origin and back facing if its vertices appear counter-clockwise from the ray origin, in object space in a left-handed coordinate system.
