---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.SupportsRenderRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.SupportsRenderRequest.html"
source_sha256: 3ca7f4079842e81b165955b24df5b20250d5a9ccf7aac1b6b6117698863395e2
---

# [RenderPipeline](Rendering.RenderPipeline.md).SupportsRenderRequest

## Declaration

```csharp
public static bool SupportsRenderRequest(Camera camera,
RequestData data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| camera | The camera to verify if it supports this render request. |
| data | The render request to verify if the render pipeline supports it. |

### Returns

**bool**
`true` if the combination of the camera and render pipeline supports the `RequestData` type.

### Description

Checks if the render pipeline supports the `RequestData` type with the camera.

Call this method before [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md) to verify if the render pipeline supports the `RequestData` render request. By default `SupportsRenderRequest` returns `false` unless the render pipeline implements [RenderPipeline.IsRenderRequestSupported](Rendering.RenderPipeline.IsRenderRequestSupported.md).  
  
For an example that uses `SupportsRenderRequest`, refer to [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md).
