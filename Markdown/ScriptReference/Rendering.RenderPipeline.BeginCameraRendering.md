---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.BeginCameraRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.BeginCameraRendering.html"
source_sha256: bf9d24bdee0403a667bd48d26537ef73a11ed0e20771a73695c2fdaa4c922fd2
---

# [RenderPipeline](Rendering.RenderPipeline.md).BeginCameraRendering

## Declaration

```csharp
protected static void BeginCameraRendering(Rendering.ScriptableRenderContext context,
Camera camera);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | Context to use for rendering the camera. |
| camera | The camera currently being rendered. |

### Description

Calls the [RenderPipelineManager.beginCameraRendering](Rendering.RenderPipelineManager-beginCameraRendering.md) delegate.

In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls this method automatically before performing rendering operations for an individual Camera. If you are writing a custom Scriptable Render Pipeline, you can call this method manually to use the [RenderPipelineManager.beginCameraRendering](Rendering.RenderPipelineManager-beginCameraRendering.md) delegate.  
  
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

            // Call the RenderPipelineManager.beginCameraRendering delegate
            BeginCameraRendering(context, camera);

            // Put your code for rendering the Camera here
        }
    }
}
```

Additional resources: [RenderPipelineManager.beginCameraRendering](Rendering.RenderPipelineManager-beginCameraRendering.md), [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md), RenderPipeline.BeginFrameRendering, RenderPipeline.EndFrameRendering, [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).
