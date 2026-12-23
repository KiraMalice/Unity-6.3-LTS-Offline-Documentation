---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureCreationFlags.EnableRandomWrite.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureCreationFlags.EnableRandomWrite.html"
source_sha256: 18222a0817081785b118371b488490b616b22a1df5e16e5d8c32f3c6c3307e38
---

# [RenderTextureCreationFlags](RenderTextureCreationFlags.md).EnableRandomWrite

## Declaration

```csharp

```

### Description

Set this flag to enable random access writes to the RenderTexture from shaders.
Normally, pixel shaders only operate on pixels they are given. Compute shaders cannot write to textures without this flag. Random write enables shaders to write to arbitrary locations on a RenderTexture. See [RenderTexture.enableRandomWrite](RenderTexture-enableRandomWrite.md) for more details, including supported platforms.
