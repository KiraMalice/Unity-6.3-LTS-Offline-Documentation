---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager.html"
source_sha256: aeede5e129665db11ff4e09f99ae42156edf073b37a28e933ca45b1e27f32475
---

# RenderPipelineManager

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Static class that manages the currently active Render Pipeline.

The RenderPipelineManager provides access to the currently active [RenderPipeline](Rendering.RenderPipeline.md) instance. It also provides a way to subscribe to various events related to the life cycle of the Render Pipeline.  
  
The following example illustrates how RenderPipelineManager can be used to check if a SRP is currently active.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class RenderPipelineManagerExample : MonoBehaviour
{
    public void Update()
    {
        if (RenderPipelineManager.currentPipeline != null) {
            Debug.Log("A scriptable render pipeline is active");
        } else {
            Debug.Log("Built-in render pipeline is active");
        }
    }
}
```

Additional resources: [How to get, set, and configure the active render pipeline](../Manual/srp-setting-render-pipeline-asset.md).

### Static Properties

| Property | Description |
| --- | --- |
| [currentPipeline](Rendering.RenderPipelineManager-currentPipeline.md) | Returns the active RenderPipeline. |
| [pipelineSwitchCompleted](Rendering.RenderPipelineManager-pipelineSwitchCompleted.md) | Indicate when Render Pipeline switch is in progress. |

### Events

| Event | Description |
| --- | --- |
| [activeRenderPipelineAssetChanged](Rendering.RenderPipelineManager-activeRenderPipelineAssetChanged.md) | Delegate that you can use to invoke custom code when the current RenderPipelineAsset between frames has changed. |
| [activeRenderPipelineCreated](Rendering.RenderPipelineManager-activeRenderPipelineCreated.md) | Delegate that you can use to invoke custom code right after RenderPipelineManager.currentPipeline is created. |
| [activeRenderPipelineDisposed](Rendering.RenderPipelineManager-activeRenderPipelineDisposed.md) | Delegate that you can use to invoke custom code right before RenderPipelineManager.currentPipeline is disposed. |
| [activeRenderPipelineTypeChanged](Rendering.RenderPipelineManager-activeRenderPipelineTypeChanged.md) | Delegate that you can use to invoke custom code when Unity changes the active render pipeline, and the new RenderPipeline has a different type to the old one. |
| [beginCameraRendering](Rendering.RenderPipelineManager-beginCameraRendering.md) | Delegate that you can use to invoke custom code before Unity renders an individual Camera. |
| [beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md) | Delegate that you can use to invoke custom code at the start of RenderPipeline.Render. |
| [beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md) | Delegate that you can use to invoke custom code at the start of RenderPipeline.Render. |
| [endCameraRendering](Rendering.RenderPipelineManager-endCameraRendering.md) | Delegate that you can use to invoke custom code after Unity renders an individual Camera. |
| [endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md) | Delegate that you can use to invoke custom code at the end of RenderPipeline.Render. |
| [endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md) | Delegate that you can use to invoke custom code at the end of RenderPipeline.Render. |
