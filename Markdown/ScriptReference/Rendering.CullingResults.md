---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CullingResults.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CullingResults.html"
source_sha256: 792d25cd765192c9a5bc45b27d0bef114ab03f99a42a25416d7f3219a514c5e9
---

# CullingResults

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A struct containing the results of a culling operation.

In the Scriptable Render Pipeline, when Unity performs a culling operation, it stores the results in a `CullingResults` struct. This data includes information about visible objects, lights, and reflection probes. Unity uses this data to render objects and process lights. A `CullingResults` struct also provides several functions to aid shadow rendering.  
  
To obtain a `CullingResults` struct, call [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md).  
  
A `CullingResults` struct is valid within the scope of a [RenderPipeline.Render](Rendering.RenderPipeline.Render.md) function; its data goes out of scope when the `Render` function returns. You can use the same `CullingResults` struct multiple times within the same render loop, and you can share a `CullingResults` struct between multiple [Cameras](Camera.md) if you know that they can see the same objects. This can save on wasted CPU operations, and therefore improve performance.  
  
After Unity performs drawing operations with `CullingResults`, you can't invoke [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md) again or modify the renderer list. The renderer list must remain consistent throughout the rendering process to avoid unpredictable results or crashes. To ensure that the renderer list isn't accidentally modified, wrap your code between [ScriptableRenderContext.PushDisableApiRenderers](Rendering.ScriptableRenderContext.PushDisableApiRenderers.md) and [ScriptableRenderContext.PopDisableApiRenderers](Rendering.ScriptableRenderContext.PopDisableApiRenderers.md).  
  
This example demonstrates how to obtain a `CullingResults` struct, and then pass it to ScriptableRenderContext.DrawRenderers.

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
        foreach (Camera camera in cameras)
        {
            // Get the culling parameters from the current camera
            camera.TryGetCullingParameters(out var cullingParameters);

            // Schedule the cull operation that populates the CullingResults struct
            CullingResults cullingResults = context.Cull(ref cullingParameters);

            // Place code that schedules drawing operations using the CullingResults struct here
            // See ScriptableRenderContext.DrawRenderers for details and examples
            // …

            // Execute all of the scheduled operations, in order
            context.Submit();
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [lightAndReflectionProbeIndexCount](Rendering.CullingResults-lightAndReflectionProbeIndexCount.md) | Gets the number of per-object light and reflection probe indices. |
| [lightIndexCount](Rendering.CullingResults-lightIndexCount.md) | Gets the number of per-object light indices. |
| [reflectionProbeIndexCount](Rendering.CullingResults-reflectionProbeIndexCount.md) | Gets the number of per-object reflection probe indices. |
| [visibleLights](Rendering.CullingResults-visibleLights.md) | Array of visible lights. |
| [visibleOffscreenVertexLights](Rendering.CullingResults-visibleOffscreenVertexLights.md) | Off-screen lights that still affect visible vertices. |
| [visibleReflectionProbes](Rendering.CullingResults-visibleReflectionProbes.md) | Array of visible reflection probes. |

### Public Methods

| Method | Description |
| --- | --- |
| [ComputeDirectionalShadowMatricesAndCullingPrimitives](Rendering.CullingResults.ComputeDirectionalShadowMatricesAndCullingPrimitives.md) | Calculates the view and projection matrices and shadow split data for a directional light. |
| [ComputePointShadowMatricesAndCullingPrimitives](Rendering.CullingResults.ComputePointShadowMatricesAndCullingPrimitives.md) | Calculates the view and projection matrices and shadow split data for a point light. |
| [ComputeSpotShadowMatricesAndCullingPrimitives](Rendering.CullingResults.ComputeSpotShadowMatricesAndCullingPrimitives.md) | Calculates the view and projection matrices and shadow split data for a spot light. |
| [FillLightAndReflectionProbeIndices](Rendering.CullingResults.FillLightAndReflectionProbeIndices.md) | Fills a buffer with per-object light indices. |
| [GetLightIndexMap](Rendering.CullingResults.GetLightIndexMap.md) | If a RenderPipeline sorts or otherwise modifies the VisibleLight list, an index remap will be necessary to properly make use of per-object light lists. |
| [GetReflectionProbeIndexMap](Rendering.CullingResults.GetReflectionProbeIndexMap.md) | If a RenderPipeline sorts or otherwise modifies the VisibleReflectionProbe list, an index remap will be necessary to properly make use of per-object reflection probe lists. |
| [GetShadowCasterBounds](Rendering.CullingResults.GetShadowCasterBounds.md) | Returns the bounding box that encapsulates the visible shadow casters. Can be used to, for instance, dynamically adjust cascade ranges. |
| [SetLightIndexMap](Rendering.CullingResults.SetLightIndexMap.md) | If a RenderPipeline sorts or otherwise modifies the VisibleLight list, an index remap will be necessary to properly make use of per-object light lists. |
| [SetReflectionProbeIndexMap](Rendering.CullingResults.SetReflectionProbeIndexMap.md) | If a RenderPipeline sorts or otherwise modifies the VisibleReflectionProbe list, an index remap will be necessary to properly make use of per-object reflection probe lists. |
