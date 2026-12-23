---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterCubemapConvolution.Specular.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterCubemapConvolution.Specular.html"
source_sha256: e4e55c6d70bc1c1750b33392e9d5d99a69431c3c81dd3c87720f53749564c408
---

# [TextureImporterCubemapConvolution](TextureImporterCubemapConvolution.md).Specular

## Declaration

```csharp

```

### Description

Specular convolution (aka Prefiltered Environment Map).

Each pixel of this [Cubemap](Cubemap.md) texture is replaced with the integral of incident illumination towards corresponding direction weighted with the Phong lobe. Each mipmap is convolved with varying Phong exponent - high resolution mipmaps represent glossy reflection while low resolution mips are very blurry and useful for very rough specular reflection.  
  
Can be used to reflect light on glossy and rough objects by sampling with the reflection vector.  
  
Additional resources: [TextureImporterSettings.cubemapConvolution](TextureImporterSettings-cubemapConvolution.md).
