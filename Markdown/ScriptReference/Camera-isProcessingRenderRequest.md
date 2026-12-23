---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-isProcessingRenderRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-isProcessingRenderRequest.html"
source_sha256: b58a305aa99cf727c5f46eb3b92910858b7564e83334713e791c3cd4adf8de0d
---

# [Camera](Camera.md).isProcessingRenderRequest

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool isProcessingRenderRequest;
```

### Description

Whether the camera is currently processing a render request.

This property will return true when the camera is currently processing a render request submitted via [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md).  
  
Additional resources: [RenderPipeline.SupportsRenderRequest](Rendering.RenderPipeline.SupportsRenderRequest.md), [StandardRequest](Rendering.RenderPipeline.StandardRequest.md).
