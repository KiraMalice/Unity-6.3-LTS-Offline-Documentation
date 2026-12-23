---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-mask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMultiGeometryInstanceConfig-mask.html"
source_sha256: c61a38b405898b6a787f3c3403ece4e0a1466207fdfa68fa20b4def174d36e5a
---

# [RayTracingMultiGeometryInstanceConfig](Rendering.RayTracingMultiGeometryInstanceConfig.md).mask

## Declaration

```csharp
public uint mask;
```

### Description

The mask used by ray tracing instances.

During acceleration structure traversal, the GPU accepts or rejects geometry based on the ray tracing instance mask and InstanceInclusionMask specified when you call the `TraceRay` HLSL function, or when you execute ray queries while calling the `TraceRayInline` HLSL function.
