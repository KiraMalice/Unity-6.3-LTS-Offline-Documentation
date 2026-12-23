---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureFormat.RGB24.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureFormat.RGB24.html"
source_sha256: 8f3218181907524bd8ebfa406991750c22c11c8ed61b762fce338ad8e10fd62a
---

# [TextureFormat](TextureFormat.md).RGB24

## Declaration

```csharp

```

### Description

Three channel (RGB) texture format, 8-bits unsigned integer per channel.

Note that there are almost no GPUs that support this format natively, so at texture load time it is converted into an [RGBA32](TextureFormat.RGBA32.md) format. RGB24 is thus only useful for some game build size savings.  
  
Additional resources: [Texture2D](Texture2D.md), [texture assets](../Manual/Textures.md).
