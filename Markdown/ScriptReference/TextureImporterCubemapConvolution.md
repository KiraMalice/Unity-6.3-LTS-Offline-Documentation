---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterCubemapConvolution.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterCubemapConvolution.html"
source_sha256: 0d7128c1005c994955d8a2d3ca5b4f765ed244c321ca1c060c0dd631b074fbb4
---

# TextureImporterCubemapConvolution

enumeration

## Declaration

```csharp

```

### Description

Defines [Cubemap](Cubemap.md) convolution mode.

This is useful if you need to pre-compute a diffuse or glossy specular reflections in the texture.  
  
Additional resources: [TextureImporterSettings.cubemapConvolution](TextureImporterSettings-cubemapConvolution.md).

### Properties

| Property | Description |
| --- | --- |
| [None](TextureImporterCubemapConvolution.None.md) | No convolution needed. This Cubemap texture represents mirror reflection or Skybox. |
| [Specular](TextureImporterCubemapConvolution.Specular.md) | Specular convolution (aka Prefiltered Environment Map). |
| [Diffuse](TextureImporterCubemapConvolution.Diffuse.md) | Diffuse convolution (aka irradiance Cubemap). |
