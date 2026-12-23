---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SparseTexture.UpdateTileRaw.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SparseTexture.UpdateTileRaw.html"
source_sha256: 5d913e3c0c7808d9c15c6ebeb88ddb99182441c38428e3a49d9b295351ea70e5
---

# [SparseTexture](SparseTexture.md).UpdateTileRaw

## Declaration

```csharp
public void UpdateTileRaw(int tileX,
int tileY,
int miplevel,
byte[] data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileX | Tile X coordinate. |
| tileY | Tile Y coordinate. |
| miplevel | Mipmap level of the texture. |
| data | Tile raw pixel data. |

### Description

Update sparse texture tile with raw pixel values.

This function behaves just like [UpdateTile](SparseTexture.UpdateTile.md), except the data you pass already needs to be in the final texture format. This is mostly useful for compressed sparse textures, where you'd want to load already precompressed tile data.  
  
Additional resources: [UnloadTile](SparseTexture.UnloadTile.md), [UpdateTile](SparseTexture.UpdateTile.md).
