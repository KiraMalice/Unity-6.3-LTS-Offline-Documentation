---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayerSmoothnessSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayerSmoothnessSource.html"
source_sha256: 0d66989cb04583c615362b75efe91444bb6d5f056b26feef815f7c1caa716941
---

# TerrainLayerSmoothnessSource

enumeration

## Declaration

```csharp

```

### Description

Source of smoothness value used in the underlying splat material of a [TerrainLayer](TerrainLayer.md) when [TerrainLayer.diffuseTexture](TerrainLayer-diffuseTexture.md) has an alpha channel.

When [TerrainLayer.diffuseTexture](TerrainLayer-diffuseTexture.md) has an alpha channel, you can set smoothness by [TerrainLayer.smoothness](TerrainLayer-smoothness.md) or through the alpha channel of the diffuse texture.

### Properties

| Property | Description |
| --- | --- |
| [Constant](TerrainLayerSmoothnessSource.Constant.md) | Smoothness value comes from TerrainLayer.smoothness. |
| [DiffuseAlphaChannel](TerrainLayerSmoothnessSource.DiffuseAlphaChannel.md) | Smoothness value comes from the alpha channel of TerrainLayer.diffuseTexture. |
