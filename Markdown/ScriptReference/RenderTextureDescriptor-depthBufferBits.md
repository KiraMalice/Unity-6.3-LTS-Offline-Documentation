---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureDescriptor-depthBufferBits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureDescriptor-depthBufferBits.html"
source_sha256: d9452eb364065a7726bf6fb3c097d2ba163147751d462cb38fd80d4b689428f2
---

# [RenderTextureDescriptor](RenderTextureDescriptor.md).depthBufferBits

## Declaration

```csharp
public int depthBufferBits;
```

### Description

The precision of the render texture's depth buffer in bits (0, 16, 24 and 32 are supported).

The minimum number of bits used for depth in the Depth/Stencil buffer format.  
  
The actual format of the depth/stencil buffer that is selected based on the given number of bits can be different per platform or graphics API. Read more about the decision tree here Additional resources: [RenderTexture.depth](RenderTexture-depth.md). Additional resources: [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md) returns the actual format that was selected.  
  
The property returns the actual number of bits for depth in the selected format. This can be different than the number of bits that was set if no format with that exact number of depth bits is available on the platform.
