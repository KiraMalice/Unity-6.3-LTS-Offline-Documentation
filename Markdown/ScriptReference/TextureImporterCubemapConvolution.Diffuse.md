---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterCubemapConvolution.Diffuse.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterCubemapConvolution.Diffuse.html"
source_sha256: 9ff75a8d813bc0adabb7c6d9db99fb409a2eb715768bf86959a2fcae46565ec0
---

# [TextureImporterCubemapConvolution](TextureImporterCubemapConvolution.md).Diffuse

## Declaration

```csharp

```

### Description

Diffuse convolution (aka irradiance [Cubemap](Cubemap.md)).

Each pixel of this [Cubemap](Cubemap.md) texture is replaced with the cosine-weighted integral of the corresponding hemisphere of incident illumination. In simpler terms texture is nicely blurred.  
  
Can be used to light diffuse object by sampling with its surface normal.  
  
Additional resources: [TextureImporterSettings.cubemapConvolution](TextureImporterSettings-cubemapConvolution.md).
