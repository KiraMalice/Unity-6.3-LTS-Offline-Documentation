---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureFormat.html"
source_sha256: 562963f94421e0e43afd8526c50c0943217545d97b2c5c9f4de0c6117638ef79
---

# RenderTextureFormat

enumeration

## Declaration

```csharp

```

### Description

Format of a [RenderTexture](RenderTexture.md).

Note that a particular render texture format might not be supported by the current platform or GPU. Use [SystemInfo.SupportsRenderTextureFormat](SystemInfo.SupportsRenderTextureFormat.md) to check before using.  
  
Additional resources: [RenderTexture](RenderTexture.md) class.

### Properties

| Property | Description |
| --- | --- |
| [ARGB32](RenderTextureFormat.ARGB32.md) | Color render texture format, 8 bits per channel. |
| [Depth](RenderTextureFormat.Depth.md) | A depth render texture format. |
| [ARGBHalf](RenderTextureFormat.ARGBHalf.md) | Color render texture format, 16 bit floating point per channel. |
| [Shadowmap](RenderTextureFormat.Shadowmap.md) | A native shadowmap render texture format. |
| [RGB565](RenderTextureFormat.RGB565.md) | Color render texture format. |
| [ARGB4444](RenderTextureFormat.ARGB4444.md) | Color render texture format, 4 bit per channel. |
| [ARGB1555](RenderTextureFormat.ARGB1555.md) | Color render texture format, 1 bit for Alpha channel, 5 bits for Red, Green and Blue channels. |
| [Default](RenderTextureFormat.Default.md) | Default color render texture format: will be chosen accordingly to Frame Buffer format and Platform. |
| [ARGB2101010](RenderTextureFormat.ARGB2101010.md) | Color render texture format. 10 bits for colors, 2 bits for alpha. |
| [DefaultHDR](RenderTextureFormat.DefaultHDR.md) | Default HDR color render texture format: will be chosen accordingly to Frame Buffer format and Platform. |
| [ARGB64](RenderTextureFormat.ARGB64.md) | Four color render texture format, 16 bits per channel, fixed point, unsigned normalized. |
| [ARGBFloat](RenderTextureFormat.ARGBFloat.md) | Color render texture format, 32 bit floating point per channel. |
| [RGFloat](RenderTextureFormat.RGFloat.md) | Two color (RG) render texture format, 32 bit floating point per channel. |
| [RGHalf](RenderTextureFormat.RGHalf.md) | Two color (RG) render texture format, 16 bit floating point per channel. |
| [RFloat](RenderTextureFormat.RFloat.md) | Scalar (R) render texture format, 32 bit floating point. |
| [RHalf](RenderTextureFormat.RHalf.md) | Scalar (R) render texture format, 16 bit floating point. |
| [R8](RenderTextureFormat.R8.md) | Single channel (R) render texture format, 8 bit integer. |
| [ARGBInt](RenderTextureFormat.ARGBInt.md) | Four channel (ARGB) render texture format, 32 bit signed integer per channel. |
| [RGInt](RenderTextureFormat.RGInt.md) | Two channel (RG) render texture format, 32 bit signed integer per channel. |
| [RInt](RenderTextureFormat.RInt.md) | Scalar (R) render texture format, 32 bit signed integer. |
| [BGRA32](RenderTextureFormat.BGRA32.md) | Color render texture format, 8 bits per channel. |
| [RGB111110Float](RenderTextureFormat.RGB111110Float.md) | Color render texture format. R and G channels are 11 bit floating point, B channel is 10 bit floating point. |
| [RG32](RenderTextureFormat.RG32.md) | Two color (RG) render texture format, 16 bits per channel, fixed point, unsigned normalized. |
| [RGBAUShort](RenderTextureFormat.RGBAUShort.md) | Four channel (RGBA) render texture format, 16 bit unsigned integer per channel. |
| [RG16](RenderTextureFormat.RG16.md) | Two channel (RG) render texture format, 8 bits per channel. |
| [BGRA10101010\_XR](RenderTextureFormat.BGRA10101010_XR.md) | Color render texture format, 10 bit per channel, extended range. |
| [BGR101010\_XR](RenderTextureFormat.BGR101010_XR.md) | Color render texture format, 10 bit per channel, extended range. |
| [R16](RenderTextureFormat.R16.md) | Single channel (R) render texture format, 16 bit integer. |
