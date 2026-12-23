---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.CalculateBrushTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.CalculateBrushTransform.html"
source_sha256: 3a7583b83071b2235b1b636f4b9c0706d9f73f832d3262460a24435f0681e9d5
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).CalculateBrushTransform

## Declaration

```csharp
public static TerrainTools.BrushTransform CalculateBrushTransform(Terrain terrain,
Vector2 brushCenterTerrainUV,
float brushSize,
float brushRotationDegrees);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | Reference terrain, defines terrain UV and object space. |
| brushCenterTerrainUV | Center point of the brush, in terrain UV space (0-1 across the terrain tile). |
| brushSize | Size of the brush, in terrain space. |
| brushRotationDegrees | Brush rotation in degrees (clockwise). |

### Returns

**BrushTransform**
Transform from terrain space to Brush UVs.

### Description

Creates a BrushTransform from the input parameters.
