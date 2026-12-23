---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintDetailsToolUtility.ClampedDetailPatchesGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintDetailsToolUtility.ClampedDetailPatchesGUI.html"
source_sha256: 5936e66e00e86dfef8f034c84321987cad83b762397aa99f4232ed4b365b4b71
---

# [PaintDetailsToolUtility](TerrainTools.PaintDetailsToolUtility.md).ClampedDetailPatchesGUI

## Declaration

```csharp
public static int ClampedDetailPatchesGUI(Terrain terrain,
out Vector2 detailMinMaxHeight,
out List<Vector4> clampedDetailPatchIconScreenPositions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| terrain | The target terrain. |
| detailMinMaxHeight | The minimum and maximum height of the details within the terrain. |
| clampedDetailPatchIconScreenPositions | The list of screen detail pactch icons within the screen positions. |

### Returns

**int**
Returns the index of the terrain patch within the screen position, returns an invalid index of -1.

### Description

Gets data on the clamped detail patches for displaying their GUI within a terrain.

Use this method to calculate the necessary data to distinguish different clamped detail patches within a terrain.
This data is also used to visualize these clamped areas when scattering details across a terrain.  
  
 Additional resources: [PaintDetailsToolUtility.DrawClampedDetailPatchGUI](TerrainTools.PaintDetailsToolUtility.DrawClampedDetailPatchGUI.md)
