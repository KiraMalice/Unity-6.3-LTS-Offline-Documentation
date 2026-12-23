---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceMaterialConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceMaterialConfig.html"
source_sha256: 6f9d406590feb706631abc211c6f07b28617130b3392a1ed3d31554994ee2527
---

# RayTracingInstanceMaterialConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This structure is used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) function to determine which types of Materials are used by Renderers when populating the acceleration structure with ray tracing instances.

[RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) function can ignore Renderers or sub-meshes that use different types of Materials as defined by this configuration. [RayTracingInstanceCullingConfig](Rendering.RayTracingInstanceCullingConfig.md) parameter contains one Material configuration for alpha tested Materials and one for transparent Materials. If a Material is not classified as transparent or alpha tested then is considered being opaque.  
  
The Material type is defined by testing one of the following properties:

- The render queue value used by the Shader or the one overriden by the Material using the Shader (see [Shader.renderQueue](Shader-renderQueue.md) and [Material.renderQueue](Material-renderQueue.md)). The value of the render queue has to be between renderQueueLowerBound and renderQueueUpperBound interval including these two values.
- An optional [Shader Tag](../Manual/SL-SubShaderTags.md) (e.g. Tags { "RenderType"="Transparent" }). The Shader used by a Material has to contain a Shader Tag from optionalShaderTags array.
- An optional [Shader Keyword](../Manual/shader-keywords.md) (e.g. #pragma shader\_feature\_local \_ALPHATEST\_ON). A Shader Keyword from optionalShaderKeywords array has to be enabled at the time when [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) is called.

Additional resources: [RayTracingInstanceCullingTest](Rendering.RayTracingInstanceCullingTest.md), [RayTracingAccelerationStructure](Rendering.RayTracingAccelerationStructure.md).

### Properties

| Property | Description |
| --- | --- |
| [optionalShaderKeywords](Rendering.RayTracingInstanceMaterialConfig-optionalShaderKeywords.md) | An array of Shader Keyword names used to determine the Material type. |
| [optionalShaderTags](Rendering.RayTracingInstanceMaterialConfig-optionalShaderTags.md) | An array of Shader Tags used to determine the Material type. |
| [renderQueueLowerBound](Rendering.RayTracingInstanceMaterialConfig-renderQueueLowerBound.md) | The lower limit of a render queue interval. |
| [renderQueueUpperBound](Rendering.RayTracingInstanceMaterialConfig-renderQueueUpperBound.md) | The upper limit of a render queue interval. |
