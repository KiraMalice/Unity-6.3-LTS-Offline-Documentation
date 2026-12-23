---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext-originTerrain.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext-originTerrain.html"
source_sha256: 903fdfdef9f98898d448e221c3fcf2dd03fb0c3eb97e077887d258a1681a31e3
---

# [PaintContext](TerrainTools.PaintContext.md).originTerrain

## Declaration

```csharp
public Terrain originTerrain;
```

### Description

(Read Only) The Terrain used to build the PaintContext.

When painting across a border, the PaintContext can refer to several Terrain tiles.
The originTerrain is used to define the terrain space (terrain-local object space) within the PaintContext.
