---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingFlags.html"
source_sha256: c7bf6261c0253b0d2663fb3d839af2b557840e7727c5325dc8a4345563d5bff0
---

# RayTracingInstanceCullingFlags

enumeration

## Declaration

```csharp

```

### Description

Flags used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).

### Properties

| Property | Description |
| --- | --- |
| [None](Rendering.RayTracingInstanceCullingFlags.None.md) | No flags are specified in RayTracingAccelerationStructure.CullInstances. |
| [EnableSphereCulling](Rendering.RayTracingInstanceCullingFlags.EnableSphereCulling.md) | Causes RayTracingAccelerationStructure.CullInstances to perform sphere culling. |
| [EnablePlaneCulling](Rendering.RayTracingInstanceCullingFlags.EnablePlaneCulling.md) | Causes RayTracingAccelerationStructure.CullInstances to perform plane culling. |
| [EnableLODCulling](Rendering.RayTracingInstanceCullingFlags.EnableLODCulling.md) | Causes RayTracingAccelerationStructure.CullInstances to perform LOD culling. |
| [ComputeMaterialsCRC](Rendering.RayTracingInstanceCullingFlags.ComputeMaterialsCRC.md) | Causes RayTracingAccelerationStructure.CullInstances to compute the CRC hash values of all unique Materials used by ray tracing instances that were added to the acceleration structure. |
| [IgnoreReflectionProbes](Rendering.RayTracingInstanceCullingFlags.IgnoreReflectionProbes.md) | Causes RayTracingAccelerationStructure.CullInstances to ignore Renderers that have a ReflectionProbe as a sibling Component. |
| [EnableSolidAngleCulling](Rendering.RayTracingInstanceCullingFlags.EnableSolidAngleCulling.md) | Causes RayTracingAccelerationStructure.CullInstances to perform solid-angle culling. |
| [EnableMeshLOD](Rendering.RayTracingInstanceCullingFlags.EnableMeshLOD.md) | Causes RayTracingAccelerationStructure.CullInstances to perform Mesh LOD selection. |
