---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.BC6H.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.BC6H.html"
source_sha256: 914c6185cf0ef8d091d065bd657be783a1a2bad674b119793ac66d92991bf468
---

# [TextureFormat](TextureFormat.md).BC6H

## Declaration

```csharp

```

### Description

HDR compressed color texture format.

BC6H format compresses RGB HDR textures to 8 bits per pixel, and is supported on DX11-class PC hardware, as well as PS4 and XboxOne.  
  
It is a good format for compressing floating point texture data (skyboxes, reflection probes, lightmaps, emissive textures), e.g.
textures that uncompressed would be in [RGBAHalf](TextureFormat.RGBAHalf.md) or [RGBAFloat](TextureFormat.RGBAFloat.md) formats. Note that BC6H does not retain the alpha channel; it only stores RGB color channels.  
  
When loading BC6H textures on a platform that doesn't support it, the texture decompresses into [RGBAHalf](TextureFormat.RGBAHalf.md) format (64 bits per pixel) at load time.  
  
Additional resources: [Texture2D.format](Texture2D-format.md), [texture assets](../Manual/Textures.md).
