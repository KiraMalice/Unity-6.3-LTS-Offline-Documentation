---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-indexCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-indexCount.html"
source_sha256: c4c63151e9b5c9c6e19d1c6b48419c1fb6974337ef974114e3ff76b001ea70ae
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).indexCount

## Declaration

```csharp
public int indexCount;
```

### Description

The amount of indices from [indexBuffer](Rendering.RayTracingGeometryInstanceConfig-indexBuffer.md) that defines this ray tracing geometry instance.

Use -1 to instruct Unity to use all the indices from [indexBuffer](Rendering.RayTracingGeometryInstanceConfig-indexBuffer.md) when building the acceleration structure associated with the ray tracing instance. If the value is positive, it must be a multiple of 3 and together with [indexStart](Rendering.RayTracingGeometryInstanceConfig-indexStart.md) it must define a valid range into [indexBuffer](Rendering.RayTracingGeometryInstanceConfig-indexBuffer.md).
