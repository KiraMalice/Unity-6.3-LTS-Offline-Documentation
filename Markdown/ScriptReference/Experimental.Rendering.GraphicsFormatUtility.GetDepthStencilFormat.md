---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetDepthStencilFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetDepthStencilFormat.html"
source_sha256: fe807139e1cfa1ade5f37077f9e79ce54f0da7e0077ea6109e6abebf4ed0b9b2
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).GetDepthStencilFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetDepthStencilFormat(int minimumDepthBits,
int minimumStencilBits);
```

### Parameters

| Parameter | Description |
| --- | --- |
| minimumDepthBits | Minimum number of bits that the format should have for the depth component. |
| minimumStencilBits | Minimum number of bits that the format should have for the stencil component. |

### Returns

**GraphicsFormat**
A GraphicsFormat that has a depth and/or stencil component.

### Description

Returns a supported depth stencil format that has 'minimumDepthBits' of bits or higher per pixel for the depth component if a compatible format exists on the current platform. If 'minimumStencilBits' is higher than 0, and a compatible format exists on the current platform, Unity returns a depth stencil format with 8 bits per pixel for the stencil component.

The minimum depth bits are rounded up to 16, 24 or 32 bits. If the minimum stencil bits are zero then the returned format will not contain a stencil component.  
  
Returns 'GraphicsFormat.None' if no formats are supported on the current platform that have the minimum amount of bits for the components.  
  
Additional resources: [RenderTexture.depthStencilFormat](RenderTexture-depthStencilFormat.md), [RenderTextureDescriptor.depthStencilFormat](RenderTextureDescriptor-depthStencilFormat.md).
