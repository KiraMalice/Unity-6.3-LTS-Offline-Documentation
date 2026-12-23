---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.BeginContextRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.BeginContextRendering.html"
source_sha256: bb0c37a2cb55b1eb9e62c653fea9c520c36660c545628a6f94cc01e735741b9b
---

# [RenderPipeline](Rendering.RenderPipeline.md).BeginContextRendering

## Declaration

```csharp
protected static void BeginContextRendering(Rendering.ScriptableRenderContext context,
List<Camera> cameras);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the cameras. |
| cameras | List of cameras currently being rendered. |

### Description

Calls the [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) and [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md) delegates.

Use the delegates that this method calls to implement functionality at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).  
  
In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls this method automatically at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md). If you are writing a custom Scriptable Render Pipeline, you can call this method yourself in the same place. This functionality is not compatible with the Built-in Render Pipeline.  
  
The delegates that this method calls work in the same way as one another, except that [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md) causes heap allocations and [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) does not. You should therefore use [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) to avoid unnecessary heap allocations and garbage collection.  
  
This method replaces RenderPipeline.BeginFrameRendering. It does everything that method does, and in addition it calls the [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) delegate. If you are writing a custom Scriptable Render Pipeline, use this method instead of RenderPipeline.BeginFrameRendering.  
  
The following code example demonstrates where to call this method if you are creating a custom Scriptable Render Pipeline:

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections.Generic;

public class ExampleRenderPipelineInstance : RenderPipeline
{
    public ExampleRenderPipelineInstance()
    {
    }

    override protected void Render(ScriptableRenderContext context, List<Camera> cameras)
    {
        // Call the RenderPipelineManager.beginContextRendering and RenderPipelineManager.beginFrameRendering delegates
        BeginContextRendering(context, cameras);

        // Put the rest of your Render method code here
    }

    // Older version of the Render function that can generate garbage, needed for backwards compatibility
    override protected void Render(ScriptableRenderContext context, Camera[] cameras)
    {
    }
}
```

Additional resources: [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md), [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md), [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md), [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).
