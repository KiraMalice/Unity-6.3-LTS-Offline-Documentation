---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig-minSolidAngle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig-minSolidAngle.html"
source_sha256: 220f87c9c9bd43b257c2c9f531c1470b97f1f54dde66dbf310df9c10172a13c8
---

# [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md).minSolidAngle

## Declaration

```csharp
public float minSolidAngle;
```

### Description

The minimum solid angle in degrees that Unity uses for culling ray tracing instances associated with the Renderers in a Scene.

If the projected solid angle of a Renderer relative to cameraPosition value from [RayTracingInstanceCullingConfig.lodParameters](Rendering.RayTracingInstanceCullingConfig-lodParameters.md) is smaller than minSolidAngle then the Renderer is not added to the acceleration structure.  
  
To enable solid angle culling, use the [RayTracingInstanceCullingFlags.EnableSolidAngleCulling](Rendering.RayTracingInstanceCullingFlags.EnableSolidAngleCulling.md) flag in [RayTracingInstanceCullingConfig.flags](Rendering.RayTracingInstanceCullingConfig-flags.md).  
  
Additional resources: [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).
