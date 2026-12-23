---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingFlags.ComputeMaterialsCRC.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingFlags.ComputeMaterialsCRC.html"
source_sha256: 215e7ac5ae834f2e7be28044302bd4898f7ca28c053192d9f0991599835c640f
---

# [RayTracingInstanceCullingFlags](Rendering.RayTracingInstanceCullingFlags.md).ComputeMaterialsCRC

## Declaration

```csharp

```

### Description

Causes [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to compute the CRC hash values of all unique Materials used by ray tracing instances that were added to the acceleration structure.

The array of Material CRC values is returned by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) in [RayTracingInstanceCullingResults](Rendering.RayTracingInstanceCullingResults.md).  
  
The cost for enabling this flag depends on how complex the Materials are and how many different Materials are used in a Scene. The CRC array can be used for example to reset the convergence during path tracing if a Material property has changed between frames.  
  
Additional resources: [Material.ComputeCRC](Material.ComputeCRC.md), [HashUtilities](HashUtilities.md).
