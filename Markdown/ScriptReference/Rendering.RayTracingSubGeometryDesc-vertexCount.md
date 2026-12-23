---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubGeometryDesc-vertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubGeometryDesc-vertexCount.html"
source_sha256: fe11a3840219b69c2a6114715bea348924ad15cd1f96bf764c45f9df97075fcc
---

# [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).vertexCount

## Declaration

```csharp
public int vertexCount;
```

### Description

The amount of vertices from a vertex buffer that defines a ray tracing geometry.

Together with [vertexStart](Rendering.RayTracingSubGeometryDesc-vertexStart.md) it defines the range of vertices that are referenced by the indices from an index buffer. In usual scenarios, the value of this field is the total amount of vertices in the vertex buffer while [indexStart](Rendering.RayTracingSubGeometryDesc-indexStart.md) and [indexCount](Rendering.RayTracingSubGeometryDesc-indexCount.md) define the sub-geometry range.
