---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingMeshInstanceConfig-mask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingMeshInstanceConfig-mask.html"
source_sha256: ed73757dbe8de0174fc4999f599b8dcf72a0b615cd7dbffbd922caab157587e2
---

# [RayTracingMeshInstanceConfig](Rendering.RayTracingMeshInstanceConfig.md).mask

## Declaration

```csharp
public uint mask;
```

### Description

The ray tracing instance mask.

During acceleration structure traversal, the GPU accepts or rejects geometry based on the instance mask and InstanceInclusionMask specified when you call the `TraceRay` HLSL function, or when you execute ray queries while calling the `TraceRayInline` HLSL function.
