---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.GetTerrainAlphaMapChecked.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.GetTerrainAlphaMapChecked.html"
source_sha256: b60ee04f9d4a43298937e3852cb693f48c11969eaf02cdff98f43a5af7a202f0
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).GetTerrainAlphaMapChecked

## Declaration

```csharp
public static Texture2D GetTerrainAlphaMapChecked(Terrain terrain,
int mapIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Terrain tile. |
| mapIndex | Index to retrieve. |

### Returns

**Texture2D**
Alphamap texture at mapIndex.

### Description

Returns the alphamap texture at mapIndex.

This function will throw an exception if the map index is out of range.
