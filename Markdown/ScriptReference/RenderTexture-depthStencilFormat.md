---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-depthStencilFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-depthStencilFormat.html"
source_sha256: f2ac2f6269e47861024501e195fb3fa11c4296ca5880ead808121fe56029ae7d
---

# [RenderTexture](RenderTexture.md).depthStencilFormat

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public Experimental.Rendering.GraphicsFormat depthStencilFormat;
```

### Description

The format of the depth/stencil buffer.

The returned format is the actual format that is used when [RenderTexture.Create](RenderTexture.Create.md) is called. This format can be different than the depth/stencil format that was set on the RenderTexture if that format is not supported on the current platform or graphics API.
RenderTexture will automatically try to use a compatible format with more bits. If the format is not supported and when no compatible format is found on this platform then the original format will be returned. This fallback to a compatible format can be disabled on a RenderTexture asset in the inspector.  
  
Additional resources: [RenderTexture.depth](RenderTexture-depth.md), [RenderTextureDescriptor.depthStencilFormat](RenderTextureDescriptor-depthStencilFormat.md), [GraphicsFormatUtility.GetDepthStencilFormat](Experimental.Rendering.GraphicsFormatUtility.GetDepthStencilFormat.md), [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).
