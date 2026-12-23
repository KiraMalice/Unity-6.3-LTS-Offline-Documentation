---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-beginCameraRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-beginCameraRendering.html"
source_sha256: cf5aa93d1d940f8b415c3046a0d8597cffc47eaa5858fff457c912318368171b
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).beginCameraRendering

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code before Unity renders an individual Camera.

When Unity calls [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md), it executes the methods in this delegate's invocation list.  
  
In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md) automatically. If you are writing a custom Scriptable Render Pipeline and you want to use this delegate, you must add a call to [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md).  
  
The following code example demonstrates how to add a method to this delegate's invocation list, and later remove it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.beginCameraRendering += OnBeginCameraRendering;
    }

    void OnBeginCameraRendering(ScriptableRenderContext context, Camera camera)
    {
        // Put the code that you want to execute before the camera renders here
        // If you are using URP or HDRP, Unity calls this method automatically
        // If you are writing a custom SRP, you must call RenderPipeline.BeginCameraRendering
    }

    void OnDestroy()
    {
        RenderPipelineManager.beginCameraRendering -= OnBeginCameraRendering;
    }
}
```

Additional resources: [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md), [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md), RenderPipeline.BeginFrameRendering, RenderPipeline.EndFrameRendering, [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md)
