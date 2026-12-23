---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingFlags.EnablePlaneCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingFlags.EnablePlaneCulling.html"
source_sha256: a99f0f25784cf0362214d4ebc3d0483ec921153e15d4ea3f4c551692204ab476
---

# [RayTracingInstanceCullingFlags](Rendering.RayTracingInstanceCullingFlags.md).EnablePlaneCulling

## Declaration

```csharp

```

### Description

Causes [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to perform plane culling.

The [Plane](Plane.md) list is defined by [RayTracingInstanceCullingConfig.planes](Rendering.RayTracingInstanceCullingConfig-planes.md).  
  
A Renderer in the Scene is accepted to the acceleration structure if its AABB lies completely or partially on the positive side off all the Planes in the list.
