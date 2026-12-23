---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ScriptableCullingParameters.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ScriptableCullingParameters.html"
source_sha256: da5622b0ef88cda60b9047a1718d93b7adf9296c2c904839ce22b9fb1feb6482
---

# ScriptableCullingParameters

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Parameters that configure a culling operation in the Scriptable Render Pipeline.

Obtain a ScriptableCullingParameters struct by calling [Camera.TryGetCullingParameters](Camera.TryGetCullingParameters.md).  
  
Note that you can obtain and view a ScriptableCullingParameters struct from a Camera in the Built-in Render Pipeline; however, changing the values has no effect.  
  
The following Scriptable Render Pipeline code demonstrates how to obtain a ScriptableCullingParameters struct from a Camera using [Camera.TryGetCullingParameters](Camera.TryGetCullingParameters.md), configure the struct, and then pass the struct to [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md) to obtain a [CullingResults](Rendering.CullingResults.md) struct. You can then use the [CullingResults](Rendering.CullingResults.md) struct in a call to ScriptableRenderContext.DrawRenderers.

```csharp
using UnityEngine;
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleRenderPipelineInstance : RenderPipeline
{
    public ExampleRenderPipelineInstance()
    {
    }

    protected override void Render(ScriptableRenderContext context, Camera[] cameras)
    {
        // Get the culling parameters from the desired Camera
        if (cameras[0].TryGetCullingParameters(out var cullingParameters))
        {
            // Change culling parameters to configure the culling operation
            cullingParameters.cullingOptions &= ~CullingOptions.OcclusionCull;
            cullingParameters.isOrthographic = false;

            // Schedule the cull operation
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

Additional resources: [Camera.TryGetCullingParameters](Camera.TryGetCullingParameters.md), [ScriptableRenderContext.Cull](Rendering.ScriptableRenderContext.Cull.md), [CullingResults](Rendering.CullingResults.md), ScriptableRenderContext.DrawRenderers.

### Static Properties

| Property | Description |
| --- | --- |
| [cullingJobsLowerLimit](Rendering.ScriptableCullingParameters-cullingJobsLowerLimit.md) | The lower limit to the value ScriptableCullingParameters.maximumPortalCullingJobs. |
| [cullingJobsUpperLimit](Rendering.ScriptableCullingParameters-cullingJobsUpperLimit.md) | The upper limit to the value ScriptableCullingParameters.maximumPortalCullingJobs. |
| [layerCount](Rendering.ScriptableCullingParameters-layerCount.md) | The amount of layers available. |
| [maximumCullingPlaneCount](Rendering.ScriptableCullingParameters-maximumCullingPlaneCount.md) | Maximum amount of culling planes that can be specified. |

### Properties

| Property | Description |
| --- | --- |
| [accurateOcclusionThreshold](Rendering.ScriptableCullingParameters-accurateOcclusionThreshold.md) | This parameter determines query distance for occlusion culling. |
| [cameraProperties](Rendering.ScriptableCullingParameters-cameraProperties.md) | Camera Properties used for culling. |
| [conservativeEnclosingSphere](Rendering.ScriptableCullingParameters-conservativeEnclosingSphere.md) | This property enables a conservative method for calculating the size and position of the minimal enclosing sphere around the frustum cascade corner points for shadow culling. |
| [cullingMask](Rendering.ScriptableCullingParameters-cullingMask.md) | The mask for the culling operation. |
| [cullingMatrix](Rendering.ScriptableCullingParameters-cullingMatrix.md) | The matrix for the culling operation. |
| [cullingOptions](Rendering.ScriptableCullingParameters-cullingOptions.md) | Flags to configure a culling operation in the Scriptable Render Pipeline. |
| [cullingPlaneCount](Rendering.ScriptableCullingParameters-cullingPlaneCount.md) | Number of culling planes to use. |
| [isOrthographic](Rendering.ScriptableCullingParameters-isOrthographic.md) | Is the cull orthographic. |
| [lodParameters](Rendering.ScriptableCullingParameters-lodParameters.md) | LODParameters for culling. |
| [maximumPortalCullingJobs](Rendering.ScriptableCullingParameters-maximumPortalCullingJobs.md) | This parameter controls how many active jobs contribute to occlusion culling. |
| [maximumVisibleLights](Rendering.ScriptableCullingParameters-maximumVisibleLights.md) | This parameter controls how many visible lights are allowed. |
| [numIterationsEnclosingSphere](Rendering.ScriptableCullingParameters-numIterationsEnclosingSphere.md) |  |
| [origin](Rendering.ScriptableCullingParameters-origin.md) | Position for the origin of the cull. |
| [reflectionProbeSortingCriteria](Rendering.ScriptableCullingParameters-reflectionProbeSortingCriteria.md) | Reflection Probe Sort options for the cull. |
| [shadowDistance](Rendering.ScriptableCullingParameters-shadowDistance.md) | Shadow distance to use for the cull. |
| [shadowNearPlaneOffset](Rendering.ScriptableCullingParameters-shadowNearPlaneOffset.md) | Offset to apply to the near camera plane when performing shadow map rendering. |
| [stereoProjectionMatrix](Rendering.ScriptableCullingParameters-stereoProjectionMatrix.md) | The projection matrix generated for single-pass stereo culling. |
| [stereoSeparationDistance](Rendering.ScriptableCullingParameters-stereoSeparationDistance.md) | Distance between the virtual eyes. |
| [stereoViewMatrix](Rendering.ScriptableCullingParameters-stereoViewMatrix.md) | The view matrix generated for single-pass stereo culling. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetCullingPlane](Rendering.ScriptableCullingParameters.GetCullingPlane.md) | Fetch the culling plane at the given index. |
| [GetLayerCullingDistance](Rendering.ScriptableCullingParameters.GetLayerCullingDistance.md) | Get the distance for the culling of a specific layer. |
| [SetCullingPlane](Rendering.ScriptableCullingParameters.SetCullingPlane.md) | Set the culling plane at a given index. |
| [SetLayerCullingDistance](Rendering.ScriptableCullingParameters.SetLayerCullingDistance.md) | Set the distance for the culling of a specific layer. |
