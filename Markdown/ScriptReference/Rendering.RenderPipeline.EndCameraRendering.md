---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.EndCameraRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.EndCameraRendering.html"
source_sha256: 14c015ce0aa27d06c8f461843c9c3e8d92bef8446674d038baff02eb03608947
---

# [RenderPipeline](Rendering.RenderPipeline.md).EndCameraRendering

## Declaration

```csharp
protected static void EndCameraRendering(Rendering.ScriptableRenderContext context,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the camera. |
| camera | The camera currently being rendered. |

### Description

Calls the [RenderPipelineManager.endCameraRendering](Rendering.RenderPipelineManager-endCameraRendering.md) delegate.

In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls this method automatically after performing rendering operations for an individual Camera. If you are writing a custom Scriptable Render Pipeline, you can call this method manually to use the [RenderPipelineManager.endCameraRendering](Rendering.RenderPipelineManager-endCameraRendering.md) delegate.  
  
The following code example demonstrates where to call this method if you are creating a custom Scriptable Render Pipeline:

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleRenderPipelineInstance : RenderPipeline
{
    public ExampleRenderPipelineInstance()
    {
    }

    override protected void Render(ScriptableRenderContext context, Camera[] cameras)
    {
        for (var i = 0; i < cameras.Length; i++)
        {
            var camera = cameras[i];

            // Put your code for rendering the Camera here

            // Call the RenderPipelineManager.endCameraRendering delegate
            EndCameraRendering(context, camera);
        }
    }
}
```

Additional resources: [RenderPipelineManager.endCameraRendering](Rendering.RenderPipelineManager-endCameraRendering.md), [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md), RenderPipeline.BeginFrameRendering, RenderPipeline.EndFrameRendering, [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).
