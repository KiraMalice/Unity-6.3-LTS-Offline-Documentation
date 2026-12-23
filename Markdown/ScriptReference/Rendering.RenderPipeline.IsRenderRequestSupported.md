---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.IsRenderRequestSupported.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.IsRenderRequestSupported.html"
source_sha256: dc3594e5e7298a5693211fc3677b40ee5b41707ad2143cdda2e0a23a2a6bfbc0
---

# [RenderPipeline](Rendering.RenderPipeline.md).IsRenderRequestSupported

## Declaration

```csharp
protected bool IsRenderRequestSupported(Camera camera,
RequestData data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera to verify if it supports this render request. |
| data | The render request to verify if the render pipeline supports it. |

### Returns

**bool**
`true` if the combination of the camera and the render pipeline supports the `RequestData` type.

### Description

Implement this method in a custom Scriptable Render Pipeline (SRP) to specify if a particular combination of camera and render request is supported.

In a custom Scriptable Render Pipeline (SRP), you need to implement this method to specify supported `RequestData` types. [RenderPipeline.SupportsRenderRequest](Rendering.RenderPipeline.SupportsRenderRequest.md) calls this method.  
  
See also: [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md), [StandardRequest](Rendering.RenderPipeline.StandardRequest.md).
