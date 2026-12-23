---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Tilemaps.ITilemap-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Tilemaps.ITilemap-ctor.html"
source_sha256: 766a874cb19cb48231717f0e4476cb642ffa0d9986c7ca57c6fb36bc31d715ba
---

# ITilemap Constructor

## Declaration

```csharp
public ITilemap(Tilemaps.Tilemap tilemap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tilemap | The [Tilemap](Tilemaps.Tilemap.md) to wrap. |

### Description

Initializes and returns an instance of [ITilemap](Tilemaps.ITilemap.md).

This will wrap the [Tilemap](Tilemaps.Tilemap.md) parameter and is passed onto [Tile](Tilemaps.Tile.md)s when information is queried from the [Tile](Tilemaps.Tile.md)s.
