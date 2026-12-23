---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingTest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingTest.html"
source_sha256: 543080f974557a2ac2f1dc9dd2c8ebfe597affac239b8a7772eb50e2953426d2
---

# RayTracingInstanceCullingTest

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A testing configuration used in [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) for adding Renderers to an acceleration structure based on their layer, [ShadowCastingMode](Rendering.ShadowCastingMode.md) and Material type.

Typically, each ray tracing effect can use a dedicated [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md) configuration.  
  
If the test passes, the value of instanceMask will be ORed into a final 8-bit ray tracing instance mask. When casting rays on the GPU using *TraceRay* HLSL function, the *instanceInclusionMask* argument of *TraceRay* is ANDed with the final 8-bit instance mask to include or reject ray tracing instances during acceleration structure traversal.  
  
Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

### Properties

| Property | Description |
| --- | --- |
| [allowAlphaTestedMaterials](Rendering.RayTracingInstanceCullingTest-allowAlphaTestedMaterials.md) | Whether to allow Renderers that use alpha tested Materials. |
| [allowOpaqueMaterials](Rendering.RayTracingInstanceCullingTest-allowOpaqueMaterials.md) | Whether to allow Renderers that use opaque Materials. |
| [allowTransparentMaterials](Rendering.RayTracingInstanceCullingTest-allowTransparentMaterials.md) | Whether to allow Renderers that use transparent Materials. |
| [allowVisualEffects](Rendering.RayTracingInstanceCullingTest-allowVisualEffects.md) | Whether to allow VFXRenderers. |
| [instanceMask](Rendering.RayTracingInstanceCullingTest-instanceMask.md) | An instance mask which affects ray-instance masking during ray tracing on the GPU. |
| [layerMask](Rendering.RayTracingInstanceCullingTest-layerMask.md) | A value that indicates which layers are accepted by this testing configuration. |
| [shadowCastingModeMask](Rendering.RayTracingInstanceCullingTest-shadowCastingModeMask.md) | A value that indicates which ShadowCastingMode values are acccepted by this testing configuration. |
