---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayer-smoothnessSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayer-smoothnessSource.html"
source_sha256: dd2a12acbb2e57a83f008685f629f635aed63f81b1890dbf15498570c1f8099f
---

# [TerrainLayer](TerrainLayer.md).smoothnessSource

[Switch to Manual](../Manual/class-TerrainLayer.md "Go to TerrainLayer Component in the Manual")

## Declaration

```csharp
public TerrainLayerSmoothnessSource smoothnessSource;
```

### Description

Choose the source for smoothness value.

Used for choosing where smoothness value comes from when [TerrainLayer.diffuseTexture](TerrainLayer-diffuseTexture.md) has an alpha channel.
Setting to [TerrainLayerSmoothnessSource.Constant](TerrainLayerSmoothnessSource.Constant.md) results in using the smoothness value set in [TerrainLayer.smoothness](TerrainLayer-smoothness.md).
Setting to [TerrainLayerSmoothnessSource.DiffuseAlphaChannel](TerrainLayerSmoothnessSource.DiffuseAlphaChannel.md) results in using smoothness value set from alpha channel of [TerrainLayer.diffuseTexture](TerrainLayer-diffuseTexture.md).
