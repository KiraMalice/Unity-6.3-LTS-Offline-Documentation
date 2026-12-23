---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.html"
source_sha256: ceeffb2a54954271e045a86332484b4337151a705dab7b46d68489f49efe3ae7
---

# RenderPipeline

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Provides a way to implement rendering logic for a Scriptable Render Pipeline.

Inherit from this class to override the [RenderPipeline.Render](Rendering.RenderPipeline.Render.md) method as part of implementing a Scriptable Render Pipeline (SRP):

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections.Generic;

public class CustomRenderPipeline : RenderPipeline
{
    protected override void Render(ScriptableRenderContext context, List<Camera> cameras)
    {
        // Implement this method to customize your SRP.
        // For a more complete example, refer to RenderPipeline.Render.
    }
}
```

For more detailed information, refer to [Creating a custom render pipeline](https://docs.unity3d.com/Packages/com.unity.render-pipelines.core@latest/index.html?subfolder=/manual/srp-custom.html) and [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).

### Properties

| Property | Description |
| --- | --- |
| [disposed](Rendering.RenderPipeline-disposed.md) | Returns true when the RenderPipeline is invalid or destroyed. |

### Protected Methods

| Method | Description |
| --- | --- |
| [IsPreviewSupported](Rendering.RenderPipeline.IsPreviewSupported.md) | Allow to specify if a camera can be previewed or not. |
| [IsRenderRequestSupported](Rendering.RenderPipeline.IsRenderRequestSupported.md) | Implement this method in a custom Scriptable Render Pipeline (SRP) to specify if a particular combination of camera and render request is supported. |
| [ProcessRenderRequests](Rendering.RenderPipeline.ProcessRenderRequests.md) | Implement this method in a custom Scriptable Render Pipeline (SRP) to execute render requests submitted using RenderPipeline.SubmitRenderRequest. |
| [Render](Rendering.RenderPipeline.Render.md) | Entry point method that defines custom rendering for this RenderPipeline. |

### Static Methods

| Method | Description |
| --- | --- |
| [BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md) | Calls the RenderPipelineManager.beginCameraRendering delegate. |
| [BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md) | Calls the RenderPipelineManager.beginContextRendering and RenderPipelineManager.beginFrameRendering delegates. |
| [EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md) | Calls the RenderPipelineManager.endCameraRendering delegate. |
| [EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md) | Calls the RenderPipelineManager.endContextRendering and RenderPipelineManager.endFrameRendering delegates. |
| [SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md) | Submits a render request to a camera using the render pipeline, outside of the Unity render loop. |
| [SupportsRenderRequest](Rendering.RenderPipeline.SupportsRenderRequest.md) | Checks if the render pipeline supports the RequestData type with the camera. |
