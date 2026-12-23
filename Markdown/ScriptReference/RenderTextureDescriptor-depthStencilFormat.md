---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-depthStencilFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-depthStencilFormat.html"
source_sha256: 61e20423efd813dd49f763bf8d75a5a38e1d488f33dfb9373222dd0162ffdd71
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).depthStencilFormat

## Declaration

```csharp
public Experimental.Rendering.GraphicsFormat depthStencilFormat;
```

### Description

The desired format of the depth/stencil buffer.

A RenderTexture can use a different but compatible format if the format is not supported on this platform or graphics API. See Also: [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md)  
  
Additional resources: [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md), [GraphicsFormatUtility.GetDepthStencilFormat](Experimental.Rendering.GraphicsFormatUtility.GetDepthStencilFormat.md), [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md).
