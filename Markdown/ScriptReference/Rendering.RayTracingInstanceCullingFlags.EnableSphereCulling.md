---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingFlags.EnableSphereCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingFlags.EnableSphereCulling.html"
source_sha256: bfc6460007c3b6029eda747eeeeef6a4ce361f1b81139535c9e1e9d578031631
---

# [RayTracingInstanceCullingFlags](Rendering.RayTracingInstanceCullingFlags.md).EnableSphereCulling

## Declaration

```csharp

```

### Description

Causes [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to perform sphere culling.

The sphere is defined by [RayTracingInstanceCullingConfig.sphereCenter](Rendering.RayTracingInstanceCullingConfig-sphereCenter.md) and [RayTracingInstanceCullingConfig.sphereRadius](Rendering.RayTracingInstanceCullingConfig-sphereRadius.md) values.  
  
A Renderer in the Scene is accepted to the acceleration structure if its AABB lies completely or partially inside the sphere.
