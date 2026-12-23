---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WSA.Tile.GetTemplate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WSA.Tile.GetTemplate.html"
source_sha256: c4a535354f6d63e7a68618398728c1cdfd3fbf5f74b69ccabbee5340239a2b6b
---

# [Tile](WSA.Tile.md).GetTemplate

## Declaration

```csharp
public static string GetTemplate(WSA.TileTemplate templ);
```

### Parameters

| Parameter | Description |
| --- | --- |
| templ | A template identifier. |

### Returns

**string**
String, which is an empty XML document to be filled and used for tile notification.

### Description

Get template XML for tile notification.

This can be used to retrieve a template for one of the predefined styles for tiles.
