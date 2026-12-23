---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-pipelineSwitchCompleted.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-pipelineSwitchCompleted.html"
source_sha256: 4ce689da4c6158c8df03532e0f5351406ca08e608bc8ccbe696c841a5f521a13
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).pipelineSwitchCompleted

## Declaration

```csharp
public static bool pipelineSwitchCompleted;
```

### Description

Indicate when Render Pipeline switch is in progress.

The value is `false` if the render pipeline is in the process of being switched. The value is `true` if the switch has completed and the render pipeline is ready for use.  
  
Unity doesn't switch the render pipeline immediately when you set [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md) or [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md). Unity only initializes a new [RenderPipeline](Rendering.RenderPipeline.md) instance the first time any [Camera](Camera.md) renders after you set a new [RenderPipelineAsset](Rendering.RenderPipelineAsset.md). You can
use this property to check if this has happened and the switch has finished.  
  
You can also subscribe to the [RenderPipelineManager.activeRenderPipelineAssetChanged](Rendering.RenderPipelineManager-activeRenderPipelineAssetChanged.md) and [RenderPipelineManager.activeRenderPipelineTypeChanged](Rendering.RenderPipelineManager-activeRenderPipelineTypeChanged.md) callbacks on the [RenderPipelineManager](Rendering.RenderPipelineManager.md) if you want to receive a callback instead of using a property.
