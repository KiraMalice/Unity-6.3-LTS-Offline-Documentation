---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineCreated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineCreated.html"
source_sha256: 1ed2cd6acf011626284acf295f1f7be99e5743418042fb25d672a20757b6d13c
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).activeRenderPipelineCreated

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code right after [RenderPipelineManager.currentPipeline](Rendering.RenderPipelineManager-currentPipeline.md) is created.

Unity does not switch the render pipeline immediately when you set [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md) or [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md). Unity only instantiate a new `RenderPipeline` instance the first time any [Camera](Camera.md) renders after you set a new `RenderPipelineAsset`. You can
subscribe to this event to know that `RenderPipeline` is created. To access the current pipeline object you can rely on [RenderPipelineManager.currentPipeline](Rendering.RenderPipelineManager-currentPipeline.md) which will point to the newly created `RenderPipeline`.

```csharp
using UnityEngine;
using UnityEngine.Rendering;


public class CurrentRenderPipelineCreatedExample : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.activeRenderPipelineCreated += RenderPipelineManager_activeRenderPipelineCreated;
    }

    private void OnDestroy()
    {
        RenderPipelineManager.activeRenderPipelineCreated -= RenderPipelineManager_activeRenderPipelineCreated;
    }

    private void RenderPipelineManager_activeRenderPipelineCreated()
    {
        Debug.Log($"Render Pipeline {RenderPipelineManager.currentPipeline.GetType().Name} is created.");
    }
}
```
