---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.Render.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.Render.html"
source_sha256: 71980f0a27e97c85bf0393e5e458dc2da44a91d13e4ebd17eede837dc227fdbc
---

# [RenderPipeline](Rendering.RenderPipeline.md).Render

## Declaration

```csharp
protected void Render(Rendering.ScriptableRenderContext context,
List<Camera> cameras);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the cameras. |
| cameras | List of cameras to render. |

### Description

Entry point method that defines custom rendering for this RenderPipeline.

This method is the entry point to the Scriptable Render Pipeline (SRP). This functionality is not compatible with the Built-in Render Pipeline.  
  
Unity calls this method automatically. In a standalone application, Unity calls this method once per frame to render the main view, and once per frame for each manual call to [Camera.Render](Camera.Render.md). In the Unity Editor, Unity calls this method once per frame for each Scene view or Game view that is visible, once per frame if if the Scene camera preview is visible, and once per frame for each manual call to [Camera.Render](Camera.Render.md).  
  
If you are using the Universal Render Pipeline (URP) or the High Definition Render Pipeline (HDRP), you can use the [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md), [RenderPipelineManager.beginCameraRendering](Rendering.RenderPipelineManager-beginCameraRendering.md), [RenderPipelineManager.endCameraRendering](Rendering.RenderPipelineManager-endCameraRendering.md) and [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) delegates to call your custom code at defined points during this method.  
  
If you are writing a custom SRP, you can either add code directly to this method body, or call the delegates yourself using [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md), [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md), [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md) and [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md).  
  
The following example code shows how to implement this method in a custom SRP:

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections.Generic;

public class ExampleRenderPipelineInstance : RenderPipeline
{
    public ExampleRenderPipelineInstance()
    {
    }

    protected override void Render(ScriptableRenderContext context, List<Camera> cameras)
    {
        // This is where you can write custom rendering code. Customize this method to customize your SRP.
        // Create and schedule a command to clear the current render target
        var cmd = new CommandBuffer();
        cmd.ClearRenderTarget(true, true, Color.red);
        context.ExecuteCommandBuffer(cmd);
        cmd.Release();

        // Tell the ScriptableRenderContext to tell the graphics API to perform the scheduled commands
        context.Submit();
    }

    // Older version of the Render function that can generate garbage, needed for backwards compatibility
    protected override void Render(ScriptableRenderContext context, Camera[] cameras)
    {
    }
}
```

Additional resources: [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md), [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md), [RenderPipelineManager.beginCameraRendering](Rendering.RenderPipelineManager-beginCameraRendering.md), [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md), [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md).

---

## Declaration

```csharp
Obsolete 


protected void Render(Rendering.ScriptableRenderContext context,
Camera[] cameras);
```

### Description

Entry point method that defines custom rendering for this RenderPipeline.

The functionality for this signature is exactly the same as for the version that uses a List of Cameras, except that this version can cause heap allocations due to array resizing.  
  
If you experience heap allocations, use the version that uses a List instead.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleRenderPipeline : RenderPipeline
{
    public ExampleRenderPipeline()
    {
    }

    protected override void Render(ScriptableRenderContext context, Camera[] cameras)
    {
        // This is where you can write custom rendering code. Customize this method to customize your SRP.
        // Create and schedule a command to clear the current render target
        var cmd = new CommandBuffer();
        cmd.ClearRenderTarget(true, true, Color.red);
        context.ExecuteCommandBuffer(cmd);
        cmd.Release();

        // Tell the ScriptableRenderContext to tell the graphics API to perform the scheduled commands
        context.Submit();
    }
}
```
