---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineDisposed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineDisposed.html"
source_sha256: 637e1a348f3c76b9be8cc8f137586aabecab4d34985d0d2def6219a368682c31
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).activeRenderPipelineDisposed

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code right before [RenderPipelineManager.currentPipeline](Rendering.RenderPipelineManager-currentPipeline.md) is disposed.

Whenever you switch [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md) or [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md), Unity will dispose the current `RenderPipeline` before instantiate the new `RenderPipeline`. You can subscribe to this event to know when current `RenderPipeline` will be disposed. To access the currently disposing `RenderPipeline` object you can rely on [RenderPipelineManager.currentPipeline](Rendering.RenderPipelineManager-currentPipeline.md).

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class CurrentRenderPipelineDisposedExample : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.activeRenderPipelineDisposed += RenderPipelineManager_activeRenderPipelineDisposed;
    }

    private void OnDestroy()
    {
        RenderPipelineManager.activeRenderPipelineDisposed -= RenderPipelineManager_activeRenderPipelineDisposed;
    }

    private void RenderPipelineManager_activeRenderPipelineDisposed()
    {
        Debug.Log($"Render Pipeline {RenderPipelineManager.currentPipeline.GetType().Name} is disposing.");
    }
}
```
