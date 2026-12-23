---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingFlags.EnableSolidAngleCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingFlags.EnableSolidAngleCulling.html"
source_sha256: e3bd9e6b6dd1bd33e73d0bf16603f9aa716a5a0f7ef99d292a3795648b3edac5
---

# [RayTracingInstanceCullingFlags](Rendering.RayTracingInstanceCullingFlags.md).EnableSolidAngleCulling

## Declaration

```csharp

```

### Description

Causes [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to perform solid-angle culling.

The minimum solid angle in degrees is defined in the [RayTracingInstanceCullingConfig.minSolidAngle](Rendering.RayTracingInstanceCullingConfig-minSolidAngle.md) property, and its apex is defined by the cameraPosition value from [RayTracingInstanceCullingConfig.lodParameters](Rendering.RayTracingInstanceCullingConfig-lodParameters.md).  
  
A Renderer in the Scene is accepted to the acceleration structure if its solid angle is larger than [RayTracingInstanceCullingConfig.minSolidAngle](Rendering.RayTracingInstanceCullingConfig-minSolidAngle.md).
