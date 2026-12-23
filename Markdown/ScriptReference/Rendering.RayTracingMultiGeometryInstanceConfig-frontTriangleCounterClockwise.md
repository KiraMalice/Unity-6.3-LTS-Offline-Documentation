---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-frontTriangleCounterClockwise.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-frontTriangleCounterClockwise.html"
source_sha256: e123c78df99d713c28f695d44ad518cbf50e7cdd77c6ae052a303063189c0fe5
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).frontTriangleCounterClockwise

## Declaration

```csharp
public bool frontTriangleCounterClockwise;
```

### Description

Whether to flip the way triangles face in the geometries reference by ray tracing instances.

By default, in object space in a left-handed coordinate system, a triangle is front facing if its vertices appear clockwise from the ray origin, and it is back facing if its vertices appear counter-clockwise from the ray origin.
