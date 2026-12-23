---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-endContextRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-endContextRendering.html"
source_sha256: 62276945c850f6af8c86f2d77b3f8bef1b7bcaee4d8c8a69e7439c5b079c60df
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).endContextRendering

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code at the end of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).

When Unity calls [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md) at the end of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md), it executes the methods in this delegate's invocation list.  
  
In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md) automatically. If you are writing a custom Scriptable Render Pipeline, you must call the method yourself. This functionality is not compatible with the Built-in Render Pipeline.  
  
This delegate works in the same way as [RenderPipelineManager.endFrameRendering](Rendering.RenderPipelineManager-endFrameRendering.md), except that this version does not cause heap allocations.  
  
The following code example demonstrates how to add a method to this delegate's invocation list, and later remove it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections.Generic;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.endContextRendering += OnEndContextRendering;
    }

    void OnEndContextRendering(ScriptableRenderContext context, List<Camera> cameras)
    {
        // Put the code that you want to execute at the end of RenderPipeline.Render here
    }

    void OnDestroy()
    {
        RenderPipelineManager.endContextRendering -= OnEndContextRendering;
    }
}
```

Additional resources: [RenderPipeline.EndContextRendering](Rendering.RenderPipeline.EndContextRendering.md), [RenderPipelineManager.beginContextRendering](Rendering.RenderPipelineManager-beginContextRendering.md), [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md), [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md).
