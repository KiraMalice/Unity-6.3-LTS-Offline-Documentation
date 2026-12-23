---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipeline.StandardRequest.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipeline.StandardRequest.html"
source_sha256: 57149315b8079f4881ff88faf935982b32b46607d2e5c4c95295e98ef9257eef
---

# StandardRequest

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Standard request type for [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md).

Default render request type. Renders the active render pipeline into the given destination and specified face, mip and/or slice.  
  
SRP Compatibility:

- URP: Renders a full URP camera stack. Only works on base cameras. To render a single camera in a stack, use UniversalRenderPipeline.SingleCameraRequest.
- HDRP: Renders an HDRP camera without [Arbitrary Output Variables](https://docs.unity3d.com/Packages/com.unity.render-pipelines.high-definition@latest/index.html?subfolder=/manual/AOVs.html) (AOVs).

Refer to [Render requests](https://docs.unity3d.com/Packages/com.unity.render-pipelines.core@latest/index.html?subfolder=/manual/User-Render-Requests.html) for more information about render requests in scriptable render pipelines (SRPs).  
  
Additional resources: [RenderPipeline.SubmitRenderRequest](Rendering.RenderPipeline.SubmitRenderRequest.md), [RenderPipeline.SupportsRenderRequest](Rendering.RenderPipeline.SupportsRenderRequest.md).

### Properties

| Property | Description |
| --- | --- |
| [destination](Rendering.RenderPipeline.StandardRequest-destination.md) | RenderTexture to store the rendering result of the request. |
| [face](Rendering.RenderPipeline.StandardRequest-face.md) | Target Cubemap face to store the rendering result. |
| [mipLevel](Rendering.RenderPipeline.StandardRequest-mipLevel.md) | Target mipLevel to store the rendering output. |
| [slice](Rendering.RenderPipeline.StandardRequest-slice.md) | Target slice to store the rendering output. |
