---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.TilemapCollider2D-maximumTileChangeCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.TilemapCollider2D-maximumTileChangeCount.html"
source_sha256: e2c0015e7096c06fa4234f0fa3a077a6cf45f7bcd60dba6bfca8e05b719993db
---

# [TilemapCollider2D](Tilemaps.TilemapCollider2D.md).maximumTileChangeCount

## Declaration

```csharp
public uint maximumTileChangeCount;
```

### Description

Maximum number of Tile Changes accumulated before doing a full collider rebuild instead of an incremental rebuild.

Change this if incremental rebuilds are slow for the number of Tile Changes accumulated.
