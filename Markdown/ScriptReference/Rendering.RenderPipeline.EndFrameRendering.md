---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.EndFrameRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.EndFrameRendering.html"
source_sha256: a1520d51c28df8658c5071e7f7950a2556d8730864b90f978944db1b86873ef0
---

**Method group is Obsolete**

# [RenderPipeline](Rendering.RenderPipeline.md).EndFrameRendering

## Declaration

```csharp
Obsolete 


protected static void EndFrameRendering(Rendering.ScriptableRenderContext context,
Camera[] cameras);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the cameras. |
| cameras | List of cameras currently being rendered. |

### Description

Calls the [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md) delegate.

This method is replaced by [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md). It is supported and documented for backwards compatibility only.  
  
If you are writing a custom Scriptable Render Pipeline, you can call this method at the end of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md) to implement functionality using the [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md) delegate.  
  
Using [RenderPipelineManager.endFrameRendering]] causes heap allocations. Using [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md) and the [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) delegate provide the same functionality, but without heap allocations. You should therefore use [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md) and the [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) delegate instead.  
  
Additional resources: [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md), RenderPipeline.BeginFrameRendering, [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md), [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).
