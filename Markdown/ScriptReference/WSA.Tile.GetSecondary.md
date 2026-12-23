---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.GetSecondary.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.GetSecondary.html"
source_sha256: e24d1772cf2105aac9ec312c443e260f79b770c9a218a819bb04dd16358f75c2
---

# [Tile](WSA.Tile.md).GetSecondary

## Declaration

```csharp
public static WSA.Tile GetSecondary(string tileId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| tileId | A tile identifier. |

### Returns

**Tile**
A Tile object or null if secondary tile does not exist (not pinned to start screen and user request is complete).

### Description

Returns the secondary tile, identified by tile id.
