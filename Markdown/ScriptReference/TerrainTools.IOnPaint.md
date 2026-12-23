---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.IOnPaint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.IOnPaint.html"
source_sha256: 13a08a944ed867ad538e19007e0423bb355dd0e99168542d7bb0a8bc33ad497a
---

# IOnPaint

interface in
UnityEditor.TerrainTools

## Declaration

```csharp

```

### Description

Interface that provides parameters and utility functions for the OnPaint event of the terrain paint tools.

Additional resources: [TerrainPaintTool<T0>.OnPaint](TerrainTools.TerrainPaintTool_1.OnPaint.md).

### Properties

| Property | Description |
| --- | --- |
| [brushSize](TerrainTools.IOnPaint-brushSize.md) | Read only. Current brush size in Terrain units (equivalent size to world units). |
| [brushStrength](TerrainTools.IOnPaint-brushStrength.md) | Read only. Current brush strength. |
| [brushTexture](TerrainTools.IOnPaint-brushTexture.md) | Read only. Current selected brush texture. |
| [hitValidTerrain](TerrainTools.IOnPaint-hitValidTerrain.md) | Read only. True if the mouse is over a valid Terrain object; otherwise false. |
| [raycastHit](TerrainTools.IOnPaint-raycastHit.md) | Read only. The raycast result for the current mouse position. This is valid when hitValidTerrain is true. |
| [uv](TerrainTools.IOnPaint-uv.md) | Read only. The normalized position (between 0 and 1) on the active Terrain. |

### Public Methods

| Method | Description |
| --- | --- |
| [Repaint](TerrainTools.IOnPaint.Repaint.md) | Instructs the Editor to repaint the tool UI, the Scene view, or both. |
