---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.BeginFrameRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.BeginFrameRendering.html"
source_sha256: 52bc14ed8396c3c8e868e8863e005c0a6361d9763dc2155449153c852d261eb4
---

**Method group is Obsolete**

# [RenderPipeline](Rendering.RenderPipeline.md).BeginFrameRendering

## Declaration

```csharp
Obsolete 


protected static void BeginFrameRendering(Rendering.ScriptableRenderContext context,
Camera[] cameras);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the cameras. |
| cameras | List of cameras currently being rendered. |

### Description

Calls the [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md) delegate.

This method is replaced by [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md). It is supported and documented for backwards compatibility only.  
  
If you are writing a custom Scriptable Render Pipeline, you can call this method at the start of your [RenderPipeline.Render](Rendering.RenderPipeline.Render.md) method to implement functionality using the [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md) delegate.  
  
Using [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md) causes heap allocations. Using [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md) and the [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) delegate provide the same functionality, but without heap allocations. You should therefore use [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md) and the [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) delegate instead.  
  
Additional resources: [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md), RenderPipeline.EndFrameRendering, [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md).
