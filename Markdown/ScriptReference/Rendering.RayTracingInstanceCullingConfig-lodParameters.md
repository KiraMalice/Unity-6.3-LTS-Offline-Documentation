---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-lodParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-lodParameters.html"
source_sha256: 9c09e735efa9075bb04c4509685e2881674814f310210dfb8573e5e84b6bcab8
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).lodParameters

## Declaration

```csharp
public Rendering.LODParameters lodParameters;
```

### Description

Parameters used for LOD culling.

LOD culling is enabled by using [RayTracingInstanceCullingFlags.EnableLODCulling](Rendering.RayTracingInstanceCullingFlags.EnableLODCulling.md) flag in [RayTracingInstanceCullingConfig.flags](Rendering.RayTracingInstanceCullingConfig-flags.md). If the flag is not used then all the Renderers in the [LODGroup](LODGroup.md) will be processes and eventually added to the acceleration structure.  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md), [QualitySettings.lodBias](QualitySettings-lodBias.md).
