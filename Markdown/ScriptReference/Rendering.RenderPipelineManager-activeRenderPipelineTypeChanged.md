---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineTypeChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-activeRenderPipelineTypeChanged.html"
source_sha256: 172fcdb58f7323103643e0b100249e7d80aa8d08f42c503b43329ce5dc299fce
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).activeRenderPipelineTypeChanged

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code when Unity changes the active render pipeline, and the new [RenderPipeline](Rendering.RenderPipeline.md) has a different type to the old one.

If the `RenderPipeline` that Unity uses to render a frame is a different type to the one from the previous frame, Unity executes the methods in this delegate's invocation list.  
  
If you are writing a tool that relies on the resources or results of a type of `RenderPipeline`, you can use this delegate to be notified of any change.  
  
The following code example demonstrates how to add a method to this delegate's invocation list, and later remove it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.activeRenderPipelineTypeChanged += OnRenderPipelineTypeChanged;
    }

    void OnRenderPipelineTypeChanged()
    {
        // Put the code that you want to execute everytime the Render Pipeline used is changed
        // You can know which pipeline is currently active by calling RenderPipelineManager.currentPipeline
    }

    void OnDestroy()
    {
        RenderPipelineManager.activeRenderPipelineTypeChanged -= OnRenderPipelineTypeChanged;
    }
}
```

Additional resources: [How to get, set, and configure the active render pipeline](../Manual/srp-setting-render-pipeline-asset.md), [GraphicsSettings.currentRenderPipeline](Rendering.GraphicsSettings-currentRenderPipeline.md), [GraphicsSettings.defaultRenderPipeline](Rendering.GraphicsSettings-defaultRenderPipeline.md), [QualitySettings.renderPipeline](QualitySettings-renderPipeline.md), [RenderPipelineManager.currentPipeline](Rendering.RenderPipelineManager-currentPipeline.md).
