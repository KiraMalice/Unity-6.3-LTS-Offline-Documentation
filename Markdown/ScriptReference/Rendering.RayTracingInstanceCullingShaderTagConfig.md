---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RayTracingInstanceCullingShaderTagConfig.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RayTracingInstanceCullingShaderTagConfig.html"
source_sha256: 81cc9d84ae79488bb9a0ab6466c3955c44d0ca746f6e42a7c59f72ab0de77f06
---

# RayTracingInstanceCullingShaderTagConfig

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A Shader Tag configuration used by [RayTracingAccelerationStructure.CullInstances](Rendering.RayTracingAccelerationStructure.CullInstances.md) to filter and classify Materials.

Additional resources: [RayTracingInstanceMaterialConfig](Rendering.RayTracingInstanceMaterialConfig.md), [Material.GetTag](Material.GetTag.md).

### Properties

| Property | Description |
| --- | --- |
| [tagId](Rendering.RayTracingInstanceCullingShaderTagConfig-tagId.md) | A shader tag id. Use ShaderTagId constructor to create one (e.g. ShaderTagId("RenderPipeline"). |
| [tagValueId](Rendering.RayTracingInstanceCullingShaderTagConfig-tagValueId.md) | A shader tag id value. Use ShaderTagId constructor to create one (e.g. ShaderTagId("UltraHDRP"). |
