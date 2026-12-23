---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SparseTexture-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SparseTexture-ctor.html"
source_sha256: 29193213899601670ec25e34cec15bcdb2c23e943ae184415d4db6101d9a5ad7
---

# SparseTexture Constructor

## Declaration

```csharp
public SparseTexture(int width,
int height,
TextureFormat textureFormat,
int mipCount,
bool linear = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | Texture width in pixels. |
| height | Texture height in pixels. |
| mipCount | Mipmap count. Pass -1 to create full mipmap chain. |
| linear | Whether texture data will be in linear or sRGB color space (default is sRGB). |
| textureFormat | Texture Format. |

### Description

Create a sparse texture.

See [SparseTexture](SparseTexture.md).
