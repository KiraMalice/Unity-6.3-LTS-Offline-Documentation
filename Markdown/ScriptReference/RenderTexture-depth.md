---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTexture-depth.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTexture-depth.html"
source_sha256: 3ef245fa3522f86dce7a7f77c7126397c1c9f12348658d6e7bc5655fd5379796
---

# [RenderTexture](RenderTexture.md).depth

[Switch to Manual](../Manual/class-RenderTexture.md "Go to RenderTexture Component in the Manual")

## Declaration

```csharp
public int depth;
```

### Description

The precision of the render texture's depth buffer in bits (0, 16, 24 and 32 are supported).

Set the format of the Depth/Stencil buffer. The selected format depends on the available formats on the platform and the desired format for 24bit depth. See [GraphicsFormatUtility.GetDepthStencilFormat](Experimental.Rendering.GraphicsFormatUtility.GetDepthStencilFormat.md) for more information on how the format is selected.  
  
The property returns the actual number of bits for depth in the selected format. This can be different than the number of bits that was set if no format with that exact number of depth bits is available on the platform. [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md) returns the actual format that was selected.  
  
Set the format directly using [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md) if you need to control exactly what format is used.  
  
Additional resources: [format](RenderTexture-graphicsFormat.md), [width](RenderTexture-width.md), [height](RenderTexture-height.md).
