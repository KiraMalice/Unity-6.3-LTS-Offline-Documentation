---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineManager-endCameraRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineManager-endCameraRendering.html"
source_sha256: 145da2a2f58bb6057f404a543cd040d753d0910d2d381fdb66b0868670ad6af9
---

# [RenderPipelineManager](Rendering.RenderPipelineManager.md).endCameraRendering

## Declaration

```csharp

```

### Description

Delegate that you can use to invoke custom code after Unity renders an individual Camera.

When Unity calls [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md), it executes the methods in this delegate's invocation list.  
  
In the Universal Render Pipeline (URP) and the High Definition Render Pipeline (HDRP), Unity calls [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md) automatically. If you are writing a custom Scriptable Render Pipeline and you want to use this delegate, you must add a call to [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md).  
  
The following code example demonstrates how to add a method to this delegate's invocation list, and later remove it.

```csharp
using UnityEngine;
using UnityEngine.Rendering;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        RenderPipelineManager.endCameraRendering += OnEndCameraRendering;
    }

    void OnEndCameraRendering(ScriptableRenderContext context, Camera camera)
    {
        // Put the code that you want to execute after the camera renders here
        // If you are using URP or HDRP, Unity calls this method automatically
        // If you are writing a custom SRP, you must call RenderPipeline.EndCameraRendering
    }

    void OnDestroy()
    {
        RenderPipelineManager.endCameraRendering -= OnEndCameraRendering;
    }
}
```

Additional resources: [RenderPipeline.BeginCameraRendering](Rendering.RenderPipeline.BeginCameraRendering.md), [RenderPipeline.EndCameraRendering](Rendering.RenderPipeline.EndCameraRendering.md), RenderPipeline.BeginFrameRendering, RenderPipeline.EndFrameRendering, [Unity Manual: Scriptable Render Pipeline](../Manual/ScriptableRenderPipeline.md)
