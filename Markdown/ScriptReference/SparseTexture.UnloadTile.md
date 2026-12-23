---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SparseTexture.UnloadTile.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SparseTexture.UnloadTile.html"
source_sha256: 7a38848a64e9119a37bf7b9bb89552902e737f141cadde720385af76787d51f0
---

# [SparseTexture](SparseTexture.md).UnloadTile

## Declaration

```csharp
public void UnloadTile(int tileX,
int tileY,
int miplevel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileX | Tile X coordinate. |
| tileY | Tile Y coordinate. |
| miplevel | Mipmap level of the texture. |

### Description

Unload sparse texture tile.

This function removes a tile at (tileX,tileY) coordinates from memory. If a tile is not present, then this function does nothing.  
  
Additional resources: [UpdateTile](SparseTexture.UpdateTile.md).
