---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingConfig.html"
source_sha256: 74891f46117380a77cc9456a21d6e1745818a23a40872c8a5b8704cc5965c401
---

# RayTracingInstanceCullingConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Parameters for culling and filtering ray tracing instances in [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md).

Additional resources: [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

### Properties

| Property | Description |
| --- | --- |
| [alphaTestedMaterialConfig](Rendering.RayTracingInstanceCullingConfig-alphaTestedMaterialConfig.md) | A configuration for defining when a Material is considered being alpha tested. |
| [flags](Rendering.RayTracingInstanceCullingConfig-flags.md) | The flags that control different options in RayTracingAccelerationStructure.CullInstances function. |
| [instanceTests](Rendering.RayTracingInstanceCullingConfig-instanceTests.md) | An array of RayTracingInstanceCullingTest objects used add Renderers to the acceleration structure based on their layer, ShadowCastingMode and Material type. |
| [lodParameters](Rendering.RayTracingInstanceCullingConfig-lodParameters.md) | Parameters used for LOD culling. |
| [materialTest](Rendering.RayTracingInstanceCullingConfig-materialTest.md) | A Material-based test used in RayTracingAccelerationStructure.CullInstances. |
| [minSolidAngle](Rendering.RayTracingInstanceCullingConfig-minSolidAngle.md) | The minimum solid angle in degrees that Unity uses for culling ray tracing instances associated with the Renderers in a Scene. |
| [planes](Rendering.RayTracingInstanceCullingConfig-planes.md) | An array of planes used for culling ray tracing instances associated with the Renderers in a Scene. |
| [sphereCenter](Rendering.RayTracingInstanceCullingConfig-sphereCenter.md) | The center of the sphere used for culling ray tracing instances associated with the Renderers in a Scene. |
| [sphereRadius](Rendering.RayTracingInstanceCullingConfig-sphereRadius.md) | The radius of the sphere used for culling ray tracing instances associated with the Renderers in a Scene. |
| [subMeshFlagsConfig](Rendering.RayTracingInstanceCullingConfig-subMeshFlagsConfig.md) | The configuration that defines the RayTracingSubMeshFlags values for different types of Materials. |
| [transparentMaterialConfig](Rendering.RayTracingInstanceCullingConfig-transparentMaterialConfig.md) | A configuration for defining when a Material is considered being transparent. |
| [triangleCullingConfig](Rendering.RayTracingInstanceCullingConfig-triangleCullingConfig.md) | A structure used for specifying ray tracing instance triangle culling options and vertex winding. |
