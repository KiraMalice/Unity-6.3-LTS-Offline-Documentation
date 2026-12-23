---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData-holesTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData-holesTexture.html"
source_sha256: b32c5edb1f419a6542017a36023a02c044025c16330f5f85e0d7e61b632eac01
---

# [TerrainData](TerrainData.md).holesTexture

## Declaration

```csharp
public Texture holesTexture;
```

### Description

Returns the Terrain holes Texture.

An uncompressed Terrain holes Texture is a RenderTexture in the Editor and at runtime. A compressed Terrain holes Texture is a Texture2D at runtime only. You might use an uncompressed Terrain holes Texture as a render target for the custom painting of Terrain holes data. Use the [TerrainData.enableHolesTextureCompression](TerrainData-enableHolesTextureCompression.md) property to enable or disable Terrain holes Texture compression at runtime.
