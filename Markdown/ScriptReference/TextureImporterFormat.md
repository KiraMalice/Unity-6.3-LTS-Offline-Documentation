---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterFormat.html"
source_sha256: 1c7e2578eb55c841a06c6e82b3e2a9cff9d7dc7775d89e13028c65b9f283f4c6
---

# TextureImporterFormat

enumeration

## Declaration

```csharp

```

### Description

Imported texture format for [TextureImporter](TextureImporter.md).

Most of the values match the ones in [TextureFormat](TextureFormat.md), with addition of the "Automatic" ones that pick the best format based
on platform and texture type or usage.  
  
Additional resources: TextureImporter.textureFormat.

### Properties

| Property | Description |
| --- | --- |
| [Automatic](TextureImporterFormat.Automatic.md) | Choose texture format automatically based on the texture parameters. |
| [DXT1](TextureImporterFormat.DXT1.md) | TextureFormat.DXT1 (BC1) compressed texture format. |
| [DXT5](TextureImporterFormat.DXT5.md) | TextureFormat.DXT5 (BC3) compressed texture format. |
| [RGB16](TextureImporterFormat.RGB16.md) | TextureFormat.RGB565 texture format. |
| [RGB24](TextureImporterFormat.RGB24.md) | TextureFormat.RGB24 texture format. |
| [Alpha8](TextureImporterFormat.Alpha8.md) | TextureFormat.Alpha8 texture format. |
| [R16](TextureImporterFormat.R16.md) | TextureFormat.R16 texture format. |
| [R8](TextureImporterFormat.R8.md) | TextureFormat.R8 texture format. |
| [RG16](TextureImporterFormat.RG16.md) | TextureFormat.RG16 texture format. |
| [ARGB16](TextureImporterFormat.ARGB16.md) | TextureFormat.ARGB4444 texture format. |
| [RGBA32](TextureImporterFormat.RGBA32.md) | TextureFormat.RGBA32 texture format. |
| [ARGB32](TextureImporterFormat.ARGB32.md) | TextureFormat.ARGB32 texture format. |
| [RGBA16](TextureImporterFormat.RGBA16.md) | TextureFormat.RGBA4444 texture format. |
| [RHalf](TextureImporterFormat.RHalf.md) | TextureFormat.RHalf half-precision floating point texture format. |
| [RGHalf](TextureImporterFormat.RGHalf.md) | TextureFormat.RGHalf half-precision floating point texture format. |
| [RGBAHalf](TextureImporterFormat.RGBAHalf.md) | TextureFormat.RGBAHalf half-precision floating point texture format. |
| [RFloat](TextureImporterFormat.RFloat.md) | TextureFormat.RFloat floating point texture format. |
| [RGFloat](TextureImporterFormat.RGFloat.md) | TextureFormat.RGFloat floating point texture format. |
| [RGBAFloat](TextureImporterFormat.RGBAFloat.md) | TextureFormat.RGBAFloat floating point RGBA texture format. |
| [RGB9E5](TextureImporterFormat.RGB9E5.md) | TextureFormat.RGB9e5Float packed unsigned floating point texture format with shared exponent. |
| [BC4](TextureImporterFormat.BC4.md) | TextureFormat.BC4 compressed texture format. |
| [BC5](TextureImporterFormat.BC5.md) | TextureFormat.BC5 compressed texture format. |
| [BC6H](TextureImporterFormat.BC6H.md) | TextureFormat.BC6H compressed HDR texture format. |
| [BC7](TextureImporterFormat.BC7.md) | TextureFormat.BC7 compressed texture format. |
| [DXT1Crunched](TextureImporterFormat.DXT1Crunched.md) | DXT1 (BC1) compressed texture format using Crunch compression for smaller storage sizes. |
| [DXT5Crunched](TextureImporterFormat.DXT5Crunched.md) | DXT5 (BC3) compressed texture format using Crunch compression for smaller storage sizes. |
| [ETC\_RGB4](TextureImporterFormat.ETC_RGB4.md) | ETC 4 bits/pixel compressed RGB texture format. |
| [EAC\_R](TextureImporterFormat.EAC_R.md) | ETC2/EAC compressed 4 bits / pixel unsigned R texture format. |
| [EAC\_R\_SIGNED](TextureImporterFormat.EAC_R_SIGNED.md) | ETC2/EAC compressed 4 bits / pixel signed R texture format. |
| [EAC\_RG](TextureImporterFormat.EAC_RG.md) | ETC2/EAC compressed 8 bits / pixel unsigned RG texture format. |
| [EAC\_RG\_SIGNED](TextureImporterFormat.EAC_RG_SIGNED.md) | ETC2/EAC compressed 4 bits / pixel signed RG texture format. |
| [ETC2\_RGB4](TextureImporterFormat.ETC2_RGB4.md) | ETC2 compressed 4 bits / pixel RGB texture format. |
| [ETC2\_RGB4\_PUNCHTHROUGH\_ALPHA](TextureImporterFormat.ETC2_RGB4_PUNCHTHROUGH_ALPHA.md) | ETC2 compressed 4 bits / pixel RGB + 1-bit alpha texture format. |
| [ETC2\_RGBA8](TextureImporterFormat.ETC2_RGBA8.md) | ETC2 compressed 8 bits / pixel RGBA texture format. |
| [ASTC\_4x4](TextureImporterFormat.ASTC_4x4.md) | ASTC compressed RGB(A) texture format, 4x4 block size. |
| [ASTC\_5x5](TextureImporterFormat.ASTC_5x5.md) | ASTC compressed RGB(A) texture format, 5x5 block size. |
| [ASTC\_6x6](TextureImporterFormat.ASTC_6x6.md) | ASTC compressed RGB(A) texture format, 6x6 block size. |
| [ASTC\_8x8](TextureImporterFormat.ASTC_8x8.md) | ASTC compressed RGB(A) texture format, 8x8 block size. |
| [ASTC\_10x10](TextureImporterFormat.ASTC_10x10.md) | ASTC compressed RGB(A) texture format, 10x10 block size. |
| [ASTC\_12x12](TextureImporterFormat.ASTC_12x12.md) | ASTC compressed RGB(A) texture format, 12x12 block size. |
| [ETC\_RGB4Crunched](TextureImporterFormat.ETC_RGB4Crunched.md) | ETC\_RGB4 compressed texture format using Crunch compression for smaller storage sizes. |
| [ETC2\_RGBA8Crunched](TextureImporterFormat.ETC2_RGBA8Crunched.md) | ETC2\_RGBA8 compressed color with alpha channel texture format using Crunch compression for smaller storage sizes. |
| [ASTC\_HDR\_4x4](TextureImporterFormat.ASTC_HDR_4x4.md) | ASTC compressed RGB(A) HDR texture format, 4x4 block size. |
| [ASTC\_HDR\_5x5](TextureImporterFormat.ASTC_HDR_5x5.md) | ASTC compressed RGB(A) HDR texture format, 5x5 block size. |
| [ASTC\_HDR\_6x6](TextureImporterFormat.ASTC_HDR_6x6.md) | ASTC compressed RGB(A) HDR texture format, 6x6 block size. |
| [ASTC\_HDR\_8x8](TextureImporterFormat.ASTC_HDR_8x8.md) | ASTC compressed RGB(A) HDR texture format, 8x8 block size. |
| [ASTC\_HDR\_10x10](TextureImporterFormat.ASTC_HDR_10x10.md) | ASTC compressed RGB(A) HDR texture format, 10x10 block size. |
| [ASTC\_HDR\_12x12](TextureImporterFormat.ASTC_HDR_12x12.md) | ASTC compressed RGB(A) HDR texture format, 12x12 block size. |
| [RG32](TextureImporterFormat.RG32.md) | TextureFormat.RG32 texture format. |
| [RGB48](TextureImporterFormat.RGB48.md) | TextureFormat.RGB48 texture format. |
| [RGBA64](TextureImporterFormat.RGBA64.md) | TextureFormat.RGBA64 texture format. |
| [R8\_SIGNED](TextureImporterFormat.R8_SIGNED.md) | TextureFormat.R8\_SIGNED texture format. |
| [RG16\_SIGNED](TextureImporterFormat.RG16_SIGNED.md) | TextureFormat.RG16\_SIGNED texture format. |
| [RGB24\_SIGNED](TextureImporterFormat.RGB24_SIGNED.md) | TextureFormat.RGB24\_SIGNED texture format. |
| [RGBA32\_SIGNED](TextureImporterFormat.RGBA32_SIGNED.md) | TextureFormat.RGBA32\_SIGNED texture format. |
| [R16\_SIGNED](TextureImporterFormat.R16_SIGNED.md) | TextureFormat.R16\_SIGNED texture format. |
| [RG32\_SIGNED](TextureImporterFormat.RG32_SIGNED.md) | TextureFormat.RG32\_SIGNED texture format. |
| [RGB48\_SIGNED](TextureImporterFormat.RGB48_SIGNED.md) | TextureFormat.RGB48\_SIGNED texture format. |
| [RGBA64\_SIGNED](TextureImporterFormat.RGBA64_SIGNED.md) | TextureFormat.RGBA64\_SIGNED texture format. |
