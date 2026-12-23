---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintDetailsToolUtility.DrawClampedDetailPatchGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintDetailsToolUtility.DrawClampedDetailPatchGUI.html"
source_sha256: 0cd1471fefa6fdef9663a01896d5ee72110f4d8e153aa78ebd8d84ba4e6e4301
---

# [PaintDetailsToolUtility](TerrainTools.PaintDetailsToolUtility.md).DrawClampedDetailPatchGUI

## Declaration

```csharp
public static void DrawClampedDetailPatchGUI(int mouseOnPatchIndex,
List<Vector4> clampedDetailPatchIconScreenPositions,
Vector2 detailMinMaxHeight,
Terrain terrain,
TerrainTools.IOnSceneGUI editContext);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mouseOnPatchIndex | The index of the patch that the mouse is hovering over. |
| clampedDetailPatchIconScreenPositions | The list of screen detail patch icons within the screen positions. |
| detailMinMaxHeight | The minimum and maximum height of the details within the terrain. |
| terrain | The target terrain. |
| editContext | The edit context object. |

### Description

Displays the clamped detail patches.

Use this method to visualize the clamped patches when scattering details across a terrain.
These clamped patches are areas where the maximum amount of detail patches are exceeded.  
  
 Additional resources: [PaintDetailsToolUtility.ClampedDetailPatchesGUI](TerrainTools.PaintDetailsToolUtility.ClampedDetailPatchesGUI.md)
