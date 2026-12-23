---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAABBsInstanceConfig-mask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAABBsInstanceConfig-mask.html"
source_sha256: 81bc6625ee3db8600bc5ad7f67beb3949628759cb60db2cabd40d625fd4ccd3f
---

# [RayTracingAABBsInstanceConfig](Rendering.RayTracingAABBsInstanceConfig.md).mask

## Declaration

```csharp
public uint mask;
```

### Description

The ray tracing instance mask.

During acceleration structure traversal, the GPU accepts or rejects geometry based on the instance mask and InstanceInclusionMask specified when you call the `TraceRay` HLSL function, or when you execute ray queries while calling the `TraceRayInline` HLSL function.
