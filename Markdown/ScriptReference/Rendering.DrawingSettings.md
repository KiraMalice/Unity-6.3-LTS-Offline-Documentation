---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DrawingSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DrawingSettings.html"
source_sha256: cc59242ec18e9d916894392bec394b7aad8bff7fdf5937e90e76439dc4f62350
---

# DrawingSettings

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Settings for ScriptableRenderContext.DrawRenderers.

DrawingSettings describes how to sort visible objects ([sortingSettings](Rendering.DrawingSettings-sortingSettings.md)) and which shader passes to use ([shaderPassName](Rendering.DrawingSettings-shaderPassName.md)).  
  
Additional resources: ScriptableRenderContext.DrawRenderers, [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [FilteringSettings](Rendering.FilteringSettings.md).  
  
OverrideMaterial vs. OverrideShader: Using the overrideMaterial parameter will override all rendered materials and their properties. The overrideShader property will force the renderers to use a different shader while preserving current material properties. Properties on the overriden material can then be accessed in the override shader. The use of override shaders is currently not supported with SRPBatcher and BatchRendererGroups. Override Shaders will have an impact on performance and should be avoided where overrideMaterial can be used. OverrideShader and OverrideMaterial can't both be used in the same drawRenderers call.

### Static Properties

| Property | Description |
| --- | --- |
| [maxShaderPasses](Rendering.DrawingSettings-maxShaderPasses.md) | The maxiumum number of passes that can be rendered in 1 DrawRenderers call. |

### Properties

| Property | Description |
| --- | --- |
| [enableDynamicBatching](Rendering.DrawingSettings-enableDynamicBatching.md) | Controls whether dynamic batching is enabled. |
| [enableInstancing](Rendering.DrawingSettings-enableInstancing.md) | Controls whether instancing is enabled. |
| [fallbackMaterial](Rendering.DrawingSettings-fallbackMaterial.md) | Sets the Material to use for any drawers in this group that don't meet the requirements. |
| [lodCrossFadeStencilMask](Rendering.DrawingSettings-lodCrossFadeStencilMask.md) | 32-bit stencil bits for LOD Cross Fade Dithering with Stencil type. |
| [mainLightIndex](Rendering.DrawingSettings-mainLightIndex.md) | Configures what light should be used as main light. |
| [overrideMaterial](Rendering.DrawingSettings-overrideMaterial.md) | Sets the Material to use for all drawers that would render in this group. |
| [overrideMaterialPassIndex](Rendering.DrawingSettings-overrideMaterialPassIndex.md) | Selects which pass of the override material to use. |
| [overrideShader](Rendering.DrawingSettings-overrideShader.md) | Sets the shader to use for all drawers that would render in this group. Override shaders do not override existing material properties. |
| [overrideShaderPassIndex](Rendering.DrawingSettings-overrideShaderPassIndex.md) | Selects which pass of the override shader to use. |
| [perObjectData](Rendering.DrawingSettings-perObjectData.md) | What kind of per-object data to setup during rendering. |
| [sortingSettings](Rendering.DrawingSettings-sortingSettings.md) | How to sort objects during rendering. |

### Constructors

| Constructor | Description |
| --- | --- |
| [DrawingSettings](Rendering.DrawingSettings-ctor.md) | Create a draw settings struct. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetShaderPassName](Rendering.DrawingSettings.GetShaderPassName.md) | Get the name of the shader pass. |
| [SetShaderPassName](Rendering.DrawingSettings.SetShaderPassName.md) | Set the name of the shader pass. |
