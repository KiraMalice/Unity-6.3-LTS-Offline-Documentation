---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-currentPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-currentPipeline.html"
source_sha256: 091a6c0d65dea5c8d2507acf489e906afce095a3af9013ffd5c075f16de41158
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).currentPipeline

## Declaration

```csharp
public static Rendering.RenderPipeline currentPipeline;
```

### Description

Returns the active [RenderPipeline](Rendering.RenderPipeline.md).

The active render pipeline is the render pipeline that Unity is currently using to render your application and parts of the Editor such as the Scene view and Game view. The active render pipeline can be a default value, or you can set override values for different quality levels.  
  
Unity updates this property only after rendering at least one frame with the active render pipeline, which can take up to four calls to [Update](MonoBehaviour.Update.md). This means that this property is `null` on startup, and does not immediately reflect changes to the active render pipeline.  
  
You can access the [RenderPipelineAsset](Rendering.RenderPipelineAsset.md) that defines the active render pipeline with [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md). `GraphicsSettings.currentRenderPipeline` is always up to date, which means that you can query it on startup or immediately after changing the active render pipeline.  
  
Additional resources: [How to get, set, and configure the active render pipeline](../Manual/srp-setting-render-pipeline-asset.md), [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md), [GraphicsSettings.defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md), [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md), [RenderPipelineManager.activeRenderPipelineTypeChanged](Rendering.RenderPipelineManager-activeRenderPipelineTypeChanged.md).
