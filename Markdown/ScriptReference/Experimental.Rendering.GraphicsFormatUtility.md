---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.html"
source_sha256: 903066b71af880738a00f52ca8f20b9c496a4a73ab0cf527e3b112e6f8ec1195
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# GraphicsFormatUtility

class in
UnityEngine.Experimental.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

This utility class contains helper functions that enable you to query properties of a [TextureFormat](TextureFormat.md), [RenderTextureFormat](RenderTextureFormat.md), or [GraphicsFormat](Experimental.Rendering.GraphicsFormat.md). This class also includes format conversion and size calculation functions.

### Static Methods

| Method | Description |
| --- | --- |
| [ComputeMipChainSize](Experimental.Rendering.GraphicsFormatUtility.ComputeMipChainSize.md) | Computes the memory size in bytes for a chain of mipmaps. |
| [ComputeMipmapSize](Experimental.Rendering.GraphicsFormatUtility.ComputeMipmapSize.md) | Computes the memory size in bytes for a single mipmap. |
| [ConvertToAlphaFormat](Experimental.Rendering.GraphicsFormatUtility.ConvertToAlphaFormat.md) | Input a GraphicsFormat to return an equivalent GraphicsFormat that includes an alpha component. |
| [GetAlphaComponentCount](Experimental.Rendering.GraphicsFormatUtility.GetAlphaComponentCount.md) | Returns the number of alpha components of the format. |
| [GetBlockHeight](Experimental.Rendering.GraphicsFormatUtility.GetBlockHeight.md) | Returns the height in texels of a texel block. |
| [GetBlockSize](Experimental.Rendering.GraphicsFormatUtility.GetBlockSize.md) | Returns the memory size in bytes of a texel block. |
| [GetBlockWidth](Experimental.Rendering.GraphicsFormatUtility.GetBlockWidth.md) | Returns the width in texels of a texel block. |
| [GetColorComponentCount](Experimental.Rendering.GraphicsFormatUtility.GetColorComponentCount.md) | Returns the number of color components of the format. |
| [GetComponentCount](Experimental.Rendering.GraphicsFormatUtility.GetComponentCount.md) | Returns the number of components this format has. |
| [GetDepthBits](Experimental.Rendering.GraphicsFormatUtility.GetDepthBits.md) | Returns the number of bits per pixel this format contains for depth. |
| [GetDepthStencilFormat](Experimental.Rendering.GraphicsFormatUtility.GetDepthStencilFormat.md) | Returns a supported depth stencil format that has 'minimumDepthBits' of bits or higher per pixel for the depth component if a compatible format exists on the current platform. If 'minimumStencilBits' is higher than 0, and a compatible format exists on the current platform, Unity returns a depth stencil format with 8 bits per pixel for the stencil component. |
| [GetFormatString](Experimental.Rendering.GraphicsFormatUtility.GetFormatString.md) | Returns a string that represents a format enum value. |
| [GetGraphicsFormat](Experimental.Rendering.GraphicsFormatUtility.GetGraphicsFormat.md) | Translates RenderTextureFormat or TextureFormat into GraphicsFormat. |
| [GetLinearFormat](Experimental.Rendering.GraphicsFormatUtility.GetLinearFormat.md) | Returns the equivalent linear format of a GraphicsFormat. For example, this function returns kFormatR8G8B8A8\_UNorm if the input is kFormatR8G8B8A8\_SRGB. If the input GraphicsFormat is already linear, this function returns the input GraphicsFormat. |
| [GetRenderTextureFormat](Experimental.Rendering.GraphicsFormatUtility.GetRenderTextureFormat.md) | Translates GraphicsFormat into RenderTextureFormat. |
| [GetSRGBFormat](Experimental.Rendering.GraphicsFormatUtility.GetSRGBFormat.md) | Returns the equivalent sRGB format of a GraphicsFormat. For example, this function returns kFormatR8G8B8A8\_SRGB if the input is kFormatR8G8B8A8\_UNorm. If the input GraphicsFormat is already sRGB, this function returns the input GraphicsFormat. If there is no equivalent sRGB format, this function returns the input GraphicsFormat. |
| [GetSwizzleA](Experimental.Rendering.GraphicsFormatUtility.GetSwizzleA.md) | Returns a FormatSwizzle enum that is mapped to the alpha channel for a given format. |
| [GetSwizzleB](Experimental.Rendering.GraphicsFormatUtility.GetSwizzleB.md) | Returns a FormatSwizzle enum that is mapped to the blue channel for a given format. |
| [GetSwizzleG](Experimental.Rendering.GraphicsFormatUtility.GetSwizzleG.md) | Returns a FormatSwizzle enum that is mapped to the green channel for a given format. |
| [GetSwizzleR](Experimental.Rendering.GraphicsFormatUtility.GetSwizzleR.md) | Returns FormatSwizzle enum of which channel is mapped to the R channel for a given format. |
| [GetTextureFormat](Experimental.Rendering.GraphicsFormatUtility.GetTextureFormat.md) | Translates GraphicsFormat into TextureFormat. |
| [HasAlphaChannel](Experimental.Rendering.GraphicsFormatUtility.HasAlphaChannel.md) | Returns true if the format has an alpha component. Returns false otherwise. |
| [Is16BitPackedFormat](Experimental.Rendering.GraphicsFormatUtility.Is16BitPackedFormat.md) | Returns true if the format is packed and a 16-bit format. Returns false otherwise. |
| [IsAlphaOnlyFormat](Experimental.Rendering.GraphicsFormatUtility.IsAlphaOnlyFormat.md) | Returns true if the format only has an alpha component. Returns false otherwise. |
| [IsAlphaTestFormat](Experimental.Rendering.GraphicsFormatUtility.IsAlphaTestFormat.md) | Returns true if the format has an alpha component with only 1 or 2 bits. Returns false otherwise. |
| [IsASTCFormat](Experimental.Rendering.GraphicsFormatUtility.IsASTCFormat.md) | Returns true if the format uses ASTC. Returns false otherwise. |
| [IsBCFormat](Experimental.Rendering.GraphicsFormatUtility.IsBCFormat.md) | Returns true if the format is a DXTC, RGTC or BPTC format. Returns false otherwise. |
| [IsBPTCFormat](Experimental.Rendering.GraphicsFormatUtility.IsBPTCFormat.md) | Returns true if the format uses BPTC. Returns false otherwise. |
| [IsCompressedFormat](Experimental.Rendering.GraphicsFormatUtility.IsCompressedFormat.md) | Returns true if the format is compressed. Returns false otherwise. |
| [IsCrunchFormat](Experimental.Rendering.GraphicsFormatUtility.IsCrunchFormat.md) | Returns true if the format data is compressed with Crunch. Returns false otherwise. |
| [IsDepthFormat](Experimental.Rendering.GraphicsFormatUtility.IsDepthFormat.md) | Returns true if the format is a depth format. Returns false otherwise. |
| [IsDepthStencilFormat](Experimental.Rendering.GraphicsFormatUtility.IsDepthStencilFormat.md) | Returns true if the format is a depth or stencil format. Returns false otherwise. |
| [IsDXTCFormat](Experimental.Rendering.GraphicsFormatUtility.IsDXTCFormat.md) | Returns true if the format uses DXTC. Returns false otherwise. |
| [IsEACFormat](Experimental.Rendering.GraphicsFormatUtility.IsEACFormat.md) | Returns true if the format uses EAC. Returns false otherwise. |
| [IsETCFormat](Experimental.Rendering.GraphicsFormatUtility.IsETCFormat.md) | Returns true if the format uses ETC and ETC2. Returns false otherwise. |
| [IsFloatFormat](Experimental.Rendering.GraphicsFormatUtility.IsFloatFormat.md) | Returns true if the format is a single precision floating point format. Returns false otherwise. |
| [IsHalfFormat](Experimental.Rendering.GraphicsFormatUtility.IsHalfFormat.md) | Returns true if the format is a half precision floating point format. Returns false otherwise. |
| [IsHDRFormat](Experimental.Rendering.GraphicsFormatUtility.IsHDRFormat.md) | Returns true if the format is capable of representing HDR data. Returns false otherwise. |
| [IsIEEE754Format](Experimental.Rendering.GraphicsFormatUtility.IsIEEE754Format.md) | Returns true if the format is a floating point format. Returns false otherwise. |
| [IsIntegerFormat](Experimental.Rendering.GraphicsFormatUtility.IsIntegerFormat.md) | Returns true if the format is an integer format. Returns false otherwise. |
| [IsNormFormat](Experimental.Rendering.GraphicsFormatUtility.IsNormFormat.md) | Returns true if the format is a normalized format. Returns false otherwise. |
| [IsPackedFormat](Experimental.Rendering.GraphicsFormatUtility.IsPackedFormat.md) | Returns true if the format is packed. Returns false otherwise. |
| [IsRGTCFormat](Experimental.Rendering.GraphicsFormatUtility.IsRGTCFormat.md) | Returns true if the format uses RGTC. Returns false otherwise. |
| [IsSignedFormat](Experimental.Rendering.GraphicsFormatUtility.IsSignedFormat.md) | Returns true if the format is a signed format. Returns false otherwise. |
| [IsSIntFormat](Experimental.Rendering.GraphicsFormatUtility.IsSIntFormat.md) | Returns true if the format is a signed and integer format. Returns false otherwise. |
| [IsSNormFormat](Experimental.Rendering.GraphicsFormatUtility.IsSNormFormat.md) | Returns true if the format is a signed normalized format. Returns false otherwise. |
| [IsSRGBFormat](Experimental.Rendering.GraphicsFormatUtility.IsSRGBFormat.md) | Returns true if the format performs sRGB to linear on read and linear to sRGB on write. Returns false otherwise. |
| [IsStencilFormat](Experimental.Rendering.GraphicsFormatUtility.IsStencilFormat.md) | Returns true if the format is a stencil format. Returns false otherwise. |
| [IsSwizzleFormat](Experimental.Rendering.GraphicsFormatUtility.IsSwizzleFormat.md) | Returns true if the format is not a RGBA format. Returns false otherwise. |
| [IsUIntFormat](Experimental.Rendering.GraphicsFormatUtility.IsUIntFormat.md) | Returns true if the format is an unsigned and integer format. Returns false otherwise. |
| [IsUNormFormat](Experimental.Rendering.GraphicsFormatUtility.IsUNormFormat.md) | Returns true if the format is an unsigned normalized format. Returns false otherwise. |
| [IsUnsignedFormat](Experimental.Rendering.GraphicsFormatUtility.IsUnsignedFormat.md) | Returns true if the format is an unsigned format. Returns false otherwise. |
| [IsXRFormat](Experimental.Rendering.GraphicsFormatUtility.IsXRFormat.md) | Returns true if the format is an extended range format. With extended range format, the blue, green, and red components are linearly encoded, and their values range from -0.752941 to 1.25098. The alpha component is always clamped to a [0.0, 1.0] range in sampling, rendering, and writing operations, despite supporting values outside this range. Returns false otherwise. |
