---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/QualitySettings.GetRenderPipelineAssetAt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/QualitySettings.GetRenderPipelineAssetAt.html"
source_sha256: 8cbdcea915a60cf3f655f89bc41332497f5741923efb3884f09c941cf5051348
---

# [QualitySettings](QualitySettings.md).GetRenderPipelineAssetAt

[Switch to Manual](../Manual/class-QualitySettings.md "Go to QualitySettings Component in the Manual")

## Declaration

```csharp
public static Rendering.RenderPipelineAsset GetRenderPipelineAssetAt(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index of the quality level. |

### Returns

**RenderPipelineAsset**
Returns `null` if the quality level does not exist, or if no asset is assigned to that quality level. Otherwise, returns the [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) that defines the override render pipeline for the quality level.

### Description

Provides a reference to the [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) that defines the override render pipeline for a given quality level.

Unity uses the default render pipeline defined in GraphicsSettings.renderPipeline and per quality level overrides to determine the active render pipeline for the current quality level. For more information, see [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md).  
  
[QualitySettings.renderPipeline](QualitySettings-renderPipeline.md)] returns the same information, but only for the current quality level.  
  
Additional resources: [How to get, set, and configure the active render pipeline](../Manual/srp-setting-render-pipeline-asset.md), [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md), [GraphicsSettings.defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md), [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md)], [GraphicsSettings.allConfiguredRenderPipelines](Rendering.GraphicsSettings-allConfiguredRenderPipelines.md).
