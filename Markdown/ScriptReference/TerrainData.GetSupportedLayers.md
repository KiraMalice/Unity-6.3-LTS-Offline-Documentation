---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetSupportedLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetSupportedLayers.html"
source_sha256: 017e866058a4cae696ac1fe4aa4cdd356dcfc5e16fa2120075329a9e8e0126f9
---

# [TerrainData](TerrainData.md).GetSupportedLayers

## Declaration

```csharp
public int[] GetSupportedLayers(int xBase,
int yBase,
int totalWidth,
int totalHeight);
```

## Declaration

```csharp
public int[] GetSupportedLayers(Vector2Int positionBase,
Vector2Int size);
```

### Description

Returns an array of all supported detail layer indices in the area.

The Terrain uses a detail layer density map. Each pixel in the map determines the amount of details objects that will be procedurally placed in the pixel area.
The layer determines the detail prototype that will be instantiated at the location.
