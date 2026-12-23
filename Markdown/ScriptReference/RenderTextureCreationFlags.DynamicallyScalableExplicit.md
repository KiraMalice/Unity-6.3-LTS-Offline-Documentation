---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureCreationFlags.DynamicallyScalableExplicit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureCreationFlags.DynamicallyScalableExplicit.html"
source_sha256: dc83e1fc90093b0bf0638f3e92b5a4a7a45f9a1fc8cce545a729edd30582cc2f
---

# [RenderTextureCreationFlags](RenderTextureCreationFlags.md).DynamicallyScalableExplicit

## Declaration

```csharp

```

### Description

Set this flag to mark this RenderTexture for Dynamic Resolution, if the target platform/graphics API supports Dynamic Resolution.

If you set this flag, you need to scale the render texture manually, instead of using `ScalableBufferManager.ResizeBuffers`.  
  
This flag is mutually exclusive with [RenderTextureCreationFlags.DynamicallyScalable](RenderTextureCreationFlags.DynamicallyScalable.md). Refer to [RenderTexture.ApplyDynamicScale](RenderTexture.ApplyDynamicScale.md) and [Dynamic resolution](../Manual/DynamicResolution.md) for more details.
