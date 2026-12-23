---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.EndContextRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.EndContextRendering.html"
source_sha256: ec05c5c1f8129a8b25958dfab637656094959a51245f40813cf9e8dc8256c552
---

# [RenderPipeline](Rendering.RenderPipeline.md).EndContextRendering

## Declaration

```csharp
protected static void EndContextRendering(Rendering.ScriptableRenderContext context,
List<Camera> cameras);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the cameras. |
| cameras | List of cameras currently being rendered. |

### Description

Calls the [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) and [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md) delegates.

Use the delegates that this method calls to implement functionality at the end of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).  
  
In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls this method automatically at the end of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md). If you are writing a custom Scriptable Render Pipeline, you can call this method yourself in the same place. This functionality is not compatible with the Built-in Render Pipeline.  
  
The delegates that this method calls work in the same way as one another, except that [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md) causes heap allocations and [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) does not. You should therefore use [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) to avoid unnecessary heap allocations and garbage collection.  
  
This method replaces RenderPipeline.EndFrameRendering. It does everything that method does, and in addition it calls the [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) delegate. If you are writing a custom Scriptable Render Pipeline, use this method instead of RenderPipeline.EndFrameRendering.  
  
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
        // Put the rest of your Render method code here

        // Call the RenderPipelineManager.endContextRendering and RenderPipelineManager.endFrameRendering delegates
        EndContextRendering(context, cameras);
    }

    // Older version of the Render function that can generate garbage, needed for backwards compatibility
    override protected void Render(ScriptableRenderContext context, Camera[] cameras)
    {
    }
}
```

Additional resources: [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md), [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md), [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md), [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md), [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md), [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).
