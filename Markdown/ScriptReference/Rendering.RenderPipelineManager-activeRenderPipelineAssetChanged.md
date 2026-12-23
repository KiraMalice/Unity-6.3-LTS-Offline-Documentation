---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineAssetChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineAssetChanged.html"
source_sha256: a424250f7a57f5d843e175601e12e0aa74a000fa2c327ce419e12fd04f1b725e
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).activeRenderPipelineAssetChanged

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The delegate that will be executed when the current RenderPipelineAsset has changed between frames. The first argument will be the previous RenderPipelineAsset, and the second argument will be the current RenderPipelineAsset. The one used to create the current [RenderPipeline](Rendering.RenderPipeline.md) used to render the last frame. |

### Description

Delegate that you can use to invoke custom code when the current RenderPipelineAsset between frames has changed.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class CurrentRenderPipelineAssetChangedExample : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.activeRenderPipelineAssetChanged += RenderPipelineManager_activeRenderPipelineAssetChanged;
    }

    private void OnDestroy()
    {
        RenderPipelineManager.activeRenderPipelineAssetChanged -= RenderPipelineManager_activeRenderPipelineAssetChanged;
    }

    private void RenderPipelineManager_activeRenderPipelineAssetChanged(RenderPipelineAsset from, RenderPipelineAsset to)
    {
        Debug.Log($"RenderPipelineAsset has changed {(from != null ? from.GetType().Name : "Built-In")} to {(to != null ? to.GetType().Name : "Built-In")}");
    }
}
```
