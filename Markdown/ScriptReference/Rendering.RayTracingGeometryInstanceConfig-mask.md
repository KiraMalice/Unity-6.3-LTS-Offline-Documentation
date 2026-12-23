---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingGeometryInstanceConfig-mask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingGeometryInstanceConfig-mask.html"
source_sha256: b1a146afc10e7b97ffb2023c750351d472eaa3cf6d40942ef859d1e4658dd6db
---

# [RayTracingGeometryInstanceConfig](Rendering.RayTracingGeometryInstanceConfig.md).mask

## Declaration

```csharp
public uint mask;
```

### Description

The ray tracing instance mask.

During acceleration structure traversal, the GPU accepts or rejects geometry based on the instance mask and InstanceInclusionMask specified when you call the `TraceRay` HLSL function, or when you execute ray queries while calling the `TraceRayInline` HLSL function.
