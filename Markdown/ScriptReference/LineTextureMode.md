---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LineTextureMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LineTextureMode.html"
source_sha256: c3fefb6c65d2b1a825a9f53f7c088227caf9e64959ade4038e10d8b2381eecf8
---

# LineTextureMode

enumeration

## Declaration

```csharp

```

### Description

Choose how textures are applied to Lines and Trails.

### Properties

| Property | Description |
| --- | --- |
| [Stretch](LineTextureMode.Stretch.md) | Map the texture once along the entire length of the line. |
| [Tile](LineTextureMode.Tile.md) | Repeat the texture along the line, based on its length in world units. To set the tiling rate, use Material.SetTextureScale. |
| [DistributePerSegment](LineTextureMode.DistributePerSegment.md) | Map the texture once along the entire length of the line, assuming all vertices are evenly spaced. |
| [RepeatPerSegment](LineTextureMode.RepeatPerSegment.md) | Repeat the texture along the line, repeating at a rate of once per line segment. To adjust the tiling rate, use Material.SetTextureScale. |
| [Static](LineTextureMode.Static.md) | Trails do not change the texture coordinates of existing points when they add or remove points. |
