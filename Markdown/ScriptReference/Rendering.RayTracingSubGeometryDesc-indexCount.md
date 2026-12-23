---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingSubGeometryDesc-indexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingSubGeometryDesc-indexCount.html"
source_sha256: ea13148e9ac3d2afa78c9a449fe37f9478afb427c8e30033299ddc497ab717a7
---

# [RayTracingSubGeometryDesc](Rendering.RayTracingSubGeometryDesc.md).indexCount

## Declaration

```csharp
public int indexCount;
```

### Description

The amount of indices from an index buffer that defines a ray tracing geometry.

This value must be a multiple of 3 and together with [indexStart](Rendering.RayTracingSubGeometryDesc-indexStart.md) it must define a valid range into an index buffer.
