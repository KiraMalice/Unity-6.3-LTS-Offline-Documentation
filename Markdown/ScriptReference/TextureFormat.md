---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.html"
source_sha256: 7318fda7f0ff697f17adfa950bbae0094158865c12325facbd778c541ad14e50
---

# TextureFormat

enumeration

## Declaration

```csharp

```

### Description

Format used when creating textures from scripts.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Create a new alpha-only texture and assign it
        // to the renderer's material
        Texture2D texture = new Texture2D(128, 128, TextureFormat.Alpha8, false);
        GetComponent<Renderer>().material.mainTexture = texture;
    }
}
```

Note that not all graphics cards support all texture formats, use [SystemInfo.SupportsTextureFormat](SystemInfo.SupportsTextureFormat.md) to check. Also, only the [Texture2D](Texture2D.md) class supports texture creation from script with Crunch compression texture formats.  
  
Additional resources: [Texture2D](Texture2D.md), [texture assets](../Manual/Textures.md).

### Properties

| Property | Description |
| --- | --- |
| [Alpha8](TextureFormat.Alpha8.md) | Alpha-only texture format, 8 bit integer. |
| [ARGB4444](TextureFormat.ARGB4444.md) | A 16 bits/pixel texture format. Texture stores color with an alpha channel. |
| [RGB24](TextureFormat.RGB24.md) | Three channel (RGB) texture format, 8-bits unsigned integer per channel. |
| [RGBA32](TextureFormat.RGBA32.md) | Four channel (RGBA) texture format, 8-bits unsigned integer per channel. |
| [ARGB32](TextureFormat.ARGB32.md) | Color with alpha texture format, 8-bits per channel. |
| [RGB565](TextureFormat.RGB565.md) | A 16 bit color texture format. |
| [R16](TextureFormat.R16.md) | Single channel (R) texture format, 16-bits unsigned integer. |
| [DXT1](TextureFormat.DXT1.md) | Compressed color texture format. |
| [DXT5](TextureFormat.DXT5.md) | Compressed color with alpha channel texture format. |
| [RGBA4444](TextureFormat.RGBA4444.md) | Color and alpha texture format, 4 bit per channel. |
| [BGRA32](TextureFormat.BGRA32.md) | Color with alpha texture format, 8-bits per channel. |
| [RHalf](TextureFormat.RHalf.md) | Scalar (R) texture format, 16 bit floating point. |
| [RGHalf](TextureFormat.RGHalf.md) | Two color (RG) texture format, 16 bit floating point per channel. |
| [RGBAHalf](TextureFormat.RGBAHalf.md) | RGB color and alpha texture format, 16 bit floating point per channel. |
| [RFloat](TextureFormat.RFloat.md) | Scalar (R) texture format, 32 bit floating point. |
| [RGFloat](TextureFormat.RGFloat.md) | Two color (RG) texture format, 32 bit floating point per channel. |
| [RGBAFloat](TextureFormat.RGBAFloat.md) | RGB color and alpha texture format, 32-bit floats per channel. |
| [YUY2](TextureFormat.YUY2.md) | A format that uses the YUV color space and is often used for video encoding or playback. |
| [RGB9e5Float](TextureFormat.RGB9e5Float.md) | RGB HDR format, with 9 bit mantissa per channel and a 5 bit shared exponent. |
| [BC4](TextureFormat.BC4.md) | Compressed one channel (R) texture format. |
| [BC5](TextureFormat.BC5.md) | Compressed two-channel (RG) texture format. |
| [BC6H](TextureFormat.BC6H.md) | HDR compressed color texture format. |
| [BC7](TextureFormat.BC7.md) | High quality compressed color texture format. |
| [DXT1Crunched](TextureFormat.DXT1Crunched.md) | Compressed color texture format with Crunch compression for smaller storage sizes. |
| [DXT5Crunched](TextureFormat.DXT5Crunched.md) | Compressed color with alpha channel texture format with Crunch compression for smaller storage sizes. |
| [ETC\_RGB4](TextureFormat.ETC_RGB4.md) | ETC (GLES2.0) 4 bits/pixel compressed RGB texture format. |
| [EAC\_R](TextureFormat.EAC_R.md) | ETC2 / EAC (GL ES 3.0) 4 bits/pixel compressed unsigned single-channel texture format. |
| [EAC\_R\_SIGNED](TextureFormat.EAC_R_SIGNED.md) | ETC2 / EAC (GL ES 3.0) 4 bits/pixel compressed signed single-channel texture format. |
| [EAC\_RG](TextureFormat.EAC_RG.md) | ETC2 / EAC (GL ES 3.0) 8 bits/pixel compressed unsigned dual-channel (RG) texture format. |
| [EAC\_RG\_SIGNED](TextureFormat.EAC_RG_SIGNED.md) | ETC2 / EAC (GL ES 3.0) 8 bits/pixel compressed signed dual-channel (RG) texture format. |
| [ETC2\_RGB](TextureFormat.ETC2_RGB.md) | ETC2 (GL ES 3.0) 4 bits/pixel compressed RGB texture format. |
| [ETC2\_RGBA1](TextureFormat.ETC2_RGBA1.md) | ETC2 (GL ES 3.0) 4 bits/pixel RGB+1-bit alpha texture format. |
| [ETC2\_RGBA8](TextureFormat.ETC2_RGBA8.md) | ETC2 (GL ES 3.0) 8 bits/pixel compressed RGBA texture format. |
| [ASTC\_4x4](TextureFormat.ASTC_4x4.md) | ASTC (4x4 pixel block in 128 bits) compressed RGB(A) texture format. |
| [ASTC\_5x5](TextureFormat.ASTC_5x5.md) | ASTC (5x5 pixel block in 128 bits) compressed RGB(A) texture format. |
| [ASTC\_6x6](TextureFormat.ASTC_6x6.md) | ASTC (6x6 pixel block in 128 bits) compressed RGB(A) texture format. |
| [ASTC\_8x8](TextureFormat.ASTC_8x8.md) | ASTC (8x8 pixel block in 128 bits) compressed RGB(A) texture format. |
| [ASTC\_10x10](TextureFormat.ASTC_10x10.md) | ASTC (10x10 pixel block in 128 bits) compressed RGB(A) texture format. |
| [ASTC\_12x12](TextureFormat.ASTC_12x12.md) | ASTC (12x12 pixel block in 128 bits) compressed RGB(A) texture format. |
| [RG16](TextureFormat.RG16.md) | Two channel (RG) texture format, 8-bits unsigned integer per channel. |
| [R8](TextureFormat.R8.md) | Single channel (R) texture format, 8-bits unsigned integer. |
| [ETC\_RGB4Crunched](TextureFormat.ETC_RGB4Crunched.md) | Compressed color texture format with Crunch compression for smaller storage sizes. |
| [ETC2\_RGBA8Crunched](TextureFormat.ETC2_RGBA8Crunched.md) | Compressed color with alpha channel texture format using Crunch compression for smaller storage sizes. |
| [ASTC\_HDR\_4x4](TextureFormat.ASTC_HDR_4x4.md) | ASTC (4x4 pixel block in 128 bits) compressed RGB(A) HDR texture format. |
| [ASTC\_HDR\_5x5](TextureFormat.ASTC_HDR_5x5.md) | ASTC (5x5 pixel block in 128 bits) compressed RGB(A) HDR texture format. |
| [ASTC\_HDR\_6x6](TextureFormat.ASTC_HDR_6x6.md) | ASTC (6x6 pixel block in 128 bits) compressed RGB(A) HDR texture format. |
| [ASTC\_HDR\_8x8](TextureFormat.ASTC_HDR_8x8.md) | ASTC (8x8 pixel block in 128 bits) compressed RGB(A) texture format. |
| [ASTC\_HDR\_10x10](TextureFormat.ASTC_HDR_10x10.md) | ASTC (10x10 pixel block in 128 bits) compressed RGB(A) HDR texture format. |
| [ASTC\_HDR\_12x12](TextureFormat.ASTC_HDR_12x12.md) | ASTC (12x12 pixel block in 128 bits) compressed RGB(A) HDR texture format. |
| [RG32](TextureFormat.RG32.md) | Two channel (RG) texture format, 16-bits unsigned integer per channel. |
| [RGB48](TextureFormat.RGB48.md) | Three channel (RGB) texture format, 16-bits unsigned integer per channel. |
| [RGBA64](TextureFormat.RGBA64.md) | Four channel (RGBA) texture format, 16-bits unsigned integer per channel. |
| [R8\_SIGNED](TextureFormat.R8_SIGNED.md) | Single channel (R) texture format, 8-bits signed integer. |
| [RG16\_SIGNED](TextureFormat.RG16_SIGNED.md) | Two channel (RG) texture format, 8-bits signed integer per channel. |
| [RGB24\_SIGNED](TextureFormat.RGB24_SIGNED.md) | Three channel (RGB) texture format, 8-bits signed integer per channel. |
| [RGBA32\_SIGNED](TextureFormat.RGBA32_SIGNED.md) | Four channel (RGBA) texture format, 8-bits signed integer per channel. |
| [R16\_SIGNED](TextureFormat.R16_SIGNED.md) | Single channel (R) texture format, 16-bits signed integer. |
| [RG32\_SIGNED](TextureFormat.RG32_SIGNED.md) | Two channel (RG) texture format, 16-bits signed integer per channel. |
| [RGB48\_SIGNED](TextureFormat.RGB48_SIGNED.md) | Three color (RGB) texture format, 16-bits signed integer per channel. |
| [RGBA64\_SIGNED](TextureFormat.RGBA64_SIGNED.md) | Four channel (RGBA) texture format, 16-bits signed integer per channel. |
