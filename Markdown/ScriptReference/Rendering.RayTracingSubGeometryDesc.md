---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubGeometryDesc.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubGeometryDesc.html"
source_sha256: 5f46bb2b2502fe5a7aa06a6541fe1d1647d113f0157d397dadf76768910a1569
---

# RayTracingSubGeometryDesc

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Struct describing a single ray tracing geometry using spans of memory in the common vertex and index buffer.

When using index buffers, you can specify the sub-geometry range using [indexStart](Rendering.RayTracingSubGeometryDesc-indexStart.md) and [indexCount](Rendering.RayTracingSubGeometryDesc-indexCount.md) with [vertexStart](Rendering.RayTracingSubGeometryDesc-vertexStart.md) being 0 and [vertexCount](Rendering.RayTracingSubGeometryDesc-vertexCount.md) being the total amount of vertices in the vertex buffer.  
  
Additional resources: [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).

### Properties

| Property | Description |
| --- | --- |
| [flags](Rendering.RayTracingSubGeometryDesc-flags.md) | Flags that determine the ray-geometry intersection behavior relative to a material used together with this geometry configuration during ray tracing. |
| [id](Rendering.RayTracingSubGeometryDesc-id.md) | An optional identifier for the ray tracing geometry. |
| [indexCount](Rendering.RayTracingSubGeometryDesc-indexCount.md) | The amount of indices from an index buffer that defines a ray tracing geometry. |
| [indexStart](Rendering.RayTracingSubGeometryDesc-indexStart.md) | The first index from an index buffer that defines a ray tracing geometry. |
| [vertexCount](Rendering.RayTracingSubGeometryDesc-vertexCount.md) | The amount of vertices from a vertex buffer that defines a ray tracing geometry. |
| [vertexStart](Rendering.RayTracingSubGeometryDesc-vertexStart.md) | The index of the first vertex from a vertex buffer that defines a ray tracing geometry. |
