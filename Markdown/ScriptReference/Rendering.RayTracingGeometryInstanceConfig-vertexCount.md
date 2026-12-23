---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-vertexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-vertexCount.html"
source_sha256: ae80d6f0dd63333804728e241645d401d672b3c6c76e16aa84b167a7c0197a6c
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).vertexCount

## Declaration

```csharp
public int vertexCount;
```

### Description

The amount of vertices from [vertexBuffer](Rendering.RayTracingGeometryInstanceConfig-vertexBuffer.md) that defines this ray tracing geometry instance.

Use -1 to instruct Unity to use all the vertices from [vertexBuffer](Rendering.RayTracingGeometryInstanceConfig-vertexBuffer.md) when building the acceleration structure associated with the ray tracing instance.
