---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.GetClampedDetailPatches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.GetClampedDetailPatches.html"
source_sha256: 3411c638aa495e4921fed115a0664771bd840b1ad705f4d056a4a715f1912931
---

# [TerrainData](TerrainData.md).GetClampedDetailPatches

## Declaration

```csharp
public Vector2Int[] GetClampedDetailPatches(float density);
```

### Parameters

| Parameter | Description |
| --- | --- |
| density | The detail density value. See [Terrain.detailObjectDensity](Terrain-detailObjectDensity.md). |

### Description

Returns an array of detail patches, which are each identified by X-Z coordinates. Detail objects in the patches are clamped to the maximum count.

This function is only available in the Editor.
