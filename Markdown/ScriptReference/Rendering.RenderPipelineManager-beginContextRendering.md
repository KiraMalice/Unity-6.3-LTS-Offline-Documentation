---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-beginContextRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-beginContextRendering.html"
source_sha256: 2c76ebfe29399b337443d86b0e28af1261b339f33dadaf1e3c28e385f43b6316
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).beginContextRendering

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md).

When Unity calls [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md) at the start of [RenderPipeline.Render](Rendering.RenderPipeline.Render.md), it executes the methods in this delegate's invocation list.  
  
In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md) automatically. If you are writing a custom Scriptable Render Pipeline, you must call the method yourself. This functionality is not compatible with the Built-in Render Pipeline.  
  
This delegate works in the same way as [RenderPipelineManager.beginFrameRendering](Rendering.RenderPipelineManager-beginFrameRendering.md), except that this version does not cause heap allocations.  
  
The following code example demonstrates how to add a method to this delegate's invocation list, and later remove it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;
using System.Collections.Generic;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.beginContextRendering += OnBeginContextRendering;
    }

    void OnBeginContextRendering(ScriptableRenderContext context, List<Camera> cameras)
    {
        // Put the code that you want to execute at the start of RenderPipeline.Render here
    }

    void OnDestroy()
    {
        RenderPipelineManager.beginContextRendering -= OnBeginContextRendering;
    }
}
```

Additional resources: [RenderPipeline.BeginContextRendering](Rendering.RenderPipeline.BeginContextRendering.md), [RenderPipelineManager.endContextRendering](Rendering.RenderPipelineManager-endContextRendering.md), [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md)
