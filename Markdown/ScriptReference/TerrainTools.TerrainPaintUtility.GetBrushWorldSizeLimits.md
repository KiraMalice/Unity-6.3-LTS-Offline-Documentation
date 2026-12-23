---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.GetBrushWorldSizeLimits.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.GetBrushWorldSizeLimits.html"
source_sha256: 27493b93a4274bdec2d5bc2f33ce44cd30445c6a8d32f489fd345f62b88e1fad
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).GetBrushWorldSizeLimits

## Declaration

```csharp
public static void GetBrushWorldSizeLimits(out float minBrushWorldSize,
out float maxBrushWorldSize,
float terrainTileWorldSize,
int terrainTileTextureResolutionPixels,
int minBrushResolutionPixels,
int maxBrushResolutionPixels);
```

### Parameters

| Parameter | Description |
| --- | --- |
| minBrushWorldSize | Returns the minimum Brush size, in world space units. |
| maxBrushWorldSize | Returns the maximum Brush size, in world space units. |
| terrainTileWorldSize | The size of a Terrain tile, in world space units. |
| terrainTileTextureResolutionPixels | The resolution of the Terrain tile texture the Brush edits, in pixels. |
| minBrushResolutionPixels | The minimum Brush resolution, in pixels. Default is 1 pixel. |
| maxBrushResolutionPixels | The maximum Brush resolution, in pixels. Default is 8192 pixels. |

### Description

Calculates the minimum and maximum Brush size limits, in world space.

Converts the minimum and maximum Brush pixel resolutions into the equivalent world space sizes.
