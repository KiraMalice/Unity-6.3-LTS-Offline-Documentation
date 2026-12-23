---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-beginFrameRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-beginFrameRendering.html"
source_sha256: 71c4820b11d0cc10710802b56077ddf1a613360522068da581a9b70ab1c40bf2
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).beginFrameRendering

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).

This delegate is replaced by [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md). It is supported and documented for backwards compatibility only.  
  
When Unity calls RenderPipeline.BeginFrameRendering, it executes the methods in this delegate's invocation list. If you are writing a custom Scriptable Render Pipeline, you can call this method at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).  
  
Using this delegate causes heap allocations. Using [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md) and the [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) delegate provide the same functionality, but without unnecessary heap allocations. You should use them instead.  
  
Additional resources: RenderPipeline.BeginFrameRendering, RenderPipeline.EndFrameRendering, [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md)
