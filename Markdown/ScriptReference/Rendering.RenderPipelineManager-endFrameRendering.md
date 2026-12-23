---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-endFrameRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-endFrameRendering.html"
source_sha256: 83506e6890612ffd483e51cb5a8b94ab37ef7c6fbd45e8767156c830286cc2ec
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).endFrameRendering

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code at the end of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).

This delegate is replaced by [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md). It is supported and documented for backwards compatibility only.  
  
When Unity calls RenderPipeline.EndFrameRendering, it executes the methods in this delegate's invocation list. If you are writing a custom Scriptable Render Pipeline, you can call this method at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).  
  
Using this delegate causes heap allocations. Using [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md) and the [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) delegate provide the same functionality, but without unnecessary heap allocations. You should use them instead.  
  
Additional resources: RenderPipeline.EndFrameRendering, RenderPipeline.BeginFrameRendering, [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md), [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md)
