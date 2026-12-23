---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.ProcessRenderRequests.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.ProcessRenderRequests.html"
source_sha256: 2be2e7e963ab792dd271d09a65cb606577584035074feed1a38f99004a23b753
---

# [RenderPipeline](Rendering.RenderPipeline.md).ProcessRenderRequests

## Declaration

```csharp
protected void ProcessRenderRequests(Rendering.ScriptableRenderContext context,
Camera camera,
RequestData renderRequest);
```

### Parameters

| Parameter | Description |
| --- | --- |
| context | The context to render the request. |
| camera | The camera to render the request. |
| renderRequest | All the necessary destination information to render the request, for example render destination, mipmap level, slice index, and so on. This information varies based on the `RequestData` type. |

### Description

Implement this method in a custom Scriptable Render Pipeline (SRP) to execute render requests submitted using [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md).

Unity calls this method with the render pipeline when you call [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md) or [Camera.SubmitRenderRequest](Camera.SubmitRenderRequest.md). If you're creating a custom Scriptable Render Pipeline, you must implement this method and [RenderPipeline.IsRenderRequestSupported](Rendering.RenderPipeline.IsRenderRequestSupported.md) to render requests outside of the Unity render loop.  
  
See also: [RenderPipeline.SupportsRenderRequest](Rendering.RenderPipeline.SupportsRenderRequest.md), [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections.Generic;

public class ExampleRenderPipelineInstance : RenderPipeline
{
    public ExampleRenderPipelineInstance()
    {
    }

    override protected bool IsRenderRequestSupported<RequestData>(Camera camera, RequestData data)
    {
        // StandardRequest is supported by this render pipeline
        if (data is StandardRequest)
            return true;

        return false;
    }

    // Process a basic render request to a Texture2D destination with a single mipmap level
    override protected void ProcessRenderRequests<RequestData>(ScriptableRenderContext context, Camera camera, RequestData renderRequest)
    {
        StandardRequest standardRequest = renderRequest as StandardRequest;

        if (standardRequest != null)
        {
            RenderTexture destination = standardRequest.destination;

            // Don't go further if there's no destination texture.
            if (destination == null)
            {
                Debug.LogError("Your render request has no destination texture. Set a destination texture before sending a request");
                return;
            }

            int mipLevel = standardRequest.mipLevel;
            int slice = standardRequest.slice;
            int face = (int)standardRequest.face;

            // If mip is 0 and target is Texture2D, immediately render to the requested destination.
            if (destination.dimension != TextureDimension.Tex2D || mipLevel != 0)
            {
                Debug.LogError("ProcessRenderRequests only support Texture2D destination with a single mipmap level. Adjust your render request");
                return;
            }

            // Store data that will be changed.
            var originalTarget = camera.targetTexture;

            camera.targetTexture = destination;

            Render(context, new Camera[] { camera });

            // Restore data.
            camera.targetTexture = originalTarget;
            Graphics.SetRenderTarget(originalTarget);
        }
        else
        {
            Debug.LogWarning("RenderRequest type: " + typeof(RequestData).FullName  + " is either invalid or unsupported by the current pipeline");
        }
    }

    override protected void Render(ScriptableRenderContext context, List<Camera> cameras)
    {
        // Put your Render method code here
    } 
}
```
