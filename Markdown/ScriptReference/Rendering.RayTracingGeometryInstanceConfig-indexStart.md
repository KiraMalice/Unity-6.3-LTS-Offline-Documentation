---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-indexStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-indexStart.html"
source_sha256: ab7768d8601148fa3dc0e12d948488da4fb731870d9af59362721f4122bb83d7
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).indexStart

## Declaration

```csharp
public uint indexStart;
```

### Description

The first index from [indexBuffer](Rendering.RayTracingGeometryInstanceConfig-indexBuffer.md) that defines this ray tracing geometry instance.

This value must be a multiple of 3 and together with [indexCount](Rendering.RayTracingGeometryInstanceConfig-indexCount.md) it must define a valid range into [indexBuffer](Rendering.RayTracingGeometryInstanceConfig-indexBuffer.md).
