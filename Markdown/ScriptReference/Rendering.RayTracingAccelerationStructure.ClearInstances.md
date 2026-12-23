---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingAccelerationStructure.ClearInstances.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingAccelerationStructure.ClearInstances.html"
source_sha256: 9dec102dd9887282da4b024acd8177d5e8e59a5aea65aae169e7f96cc2b8c6fe
---

# [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).ClearInstances

## Declaration

```csharp
public void ClearInstances();
```

### Description

Removes all ray tracing instances from the RayTracingAccelerationStructure.

Note that in order to reflect this action on the GPU, building the acceleration structure has to be triggered by calling [RayTracingAccelerationStructure.Build](Rendering.RayTracingAccelerationStructure.Build.md) or [CommandBuffer.BuildRayTracingAccelerationStructure](Rendering.CommandBuffer.BuildRayTracingAccelerationStructure.md).  
  
Additional resources: [RayTracingAccelerationStructure.AddInstance](Rendering.RayTracingAccelerationStructure.AddInstance.md).
