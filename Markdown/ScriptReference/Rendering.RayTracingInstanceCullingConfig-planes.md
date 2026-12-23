---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-planes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-planes.html"
source_sha256: e28b2cd538fef0c0097c6294f5d30a979ccd0d2857eb14da6abe6aa9e52cd99a
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).planes

## Declaration

```csharp
public Plane[] planes;
```

### Description

An array of planes used for culling ray tracing instances associated with the Renderers in a Scene.

To enable plane culling, use [RayTracingInstanceCullingFlags.EnablePlaneCulling](Rendering.RayTracingInstanceCullingFlags.EnablePlaneCulling.md) flag in [RayTracingInstanceCullingConfig.flags](Rendering.RayTracingInstanceCullingConfig-flags.md).  
  
A Renderer in the Scene is accepted to the acceleration structure if its AABB lies completely or partially on the positive side off all the Planes in the array.  
  
Additional resources: [Plane](Plane.md), [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
