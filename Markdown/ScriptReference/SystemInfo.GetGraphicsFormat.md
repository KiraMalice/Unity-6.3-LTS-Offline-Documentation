---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo.GetGraphicsFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo.GetGraphicsFormat.html"
source_sha256: 14d0622c54ea8b5ceccf87f4f0eadabc8d0d42af9bb295d61846326419988b7e
---

# [SystemInfo](SystemInfo.md).GetGraphicsFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetGraphicsFormat(Experimental.Rendering.DefaultFormat format);
```

### Parameters

| Parameter | Description |
| --- | --- |
| format | The [DefaultFormat](Experimental.Rendering.DefaultFormat.md) format to look up. |

### Description

Returns the platform-specific GraphicsFormat that is associated with the DefaultFormat.

You can create a RenderTexture with [DefaultFormat.DepthStencil](Experimental.Rendering.DefaultFormat.DepthStencil.md) by setting the resulting [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) to [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md), [RenderTextureDescriptor.depthStencilFormat](RenderTextureDescriptor-depthStencilFormat.md) or by using one of the constructors.  
  
To create a [RenderTexture](RenderTexture.md) that you can use as a shadow map, set the [ShadowSamplingMode](Rendering.ShadowSamplingMode.md) using [RenderTextureDescriptor.shadowSamplingMode](RenderTextureDescriptor-shadowSamplingMode.md). If you only set the depth or stencil format and not the [ShadowSamplingMode](Rendering.ShadowSamplingMode.md) then you will not have a valid shadow map.  
  
Additional resources: [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md) enum and [DefaultFormat](Experimental.Rendering.DefaultFormat.md).
