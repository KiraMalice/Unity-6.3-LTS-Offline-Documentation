---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.CreateOrUpdateSecondary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.CreateOrUpdateSecondary.html"
source_sha256: c288c365874c01a8dc4f8f73cdeb87405b5bae0e2ec2382b4e096dd4a28e2b2e
---

# [Tile](WSA.Tile.md).CreateOrUpdateSecondary

## Declaration

```csharp
public static WSA.Tile CreateOrUpdateSecondary(WSA.SecondaryTileData data);
```

## Declaration

```csharp
public static WSA.Tile CreateOrUpdateSecondary(WSA.SecondaryTileData data,
Vector2 pos);
```

## Declaration

```csharp
public static WSA.Tile CreateOrUpdateSecondary(WSA.SecondaryTileData data,
Rect area);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The data used to create or update secondary tile. |
| pos | The coordinates for a request to create new tile. |
| area | The area on the screen above which the request to create new tile will be displayed. |

### Returns

**Tile**
New Tile object, that can be used for further work with the tile.

### Description

Creates new or updates existing secondary tile.

TileId is required to be set in data, displayName is required when creating and can not be updated.
When used to create new tile, this function displays a request on the screen. Tile will be created if user agrees to pin it to start screen.
