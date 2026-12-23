---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetHolesDelayLOD.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetHolesDelayLOD.html"
source_sha256: 07594754ca65a6ca0474ce5daddd796f7cbc1f4cf14d99cca7d8cb0e12e664e9
---

# [TerrainData](TerrainData.md).SetHolesDelayLOD

## Declaration

```csharp
public void SetHolesDelayLOD(int xBase,
int yBase,
bool[,] holes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| xBase | First x index of Terrain holes samples to set. |
| yBase | First y index of Terrain holes samples to set. |
| holes | Array of Terrain holes samples to set (array indexed as [y,x]). |

### Description

Sets an array of Terrain holes samples.

Sets Terrain holes data using a two-dimensional array of Terrain holes samples. The samples are represented as bool values: `true` for surface and `false` for hole. The array dimensions define the area affected, which starts at `xBase` and `yBase`. The Terrain holes array is indexed as [y,x].  
  
Unlike [TerrainData.SetHoles](TerrainData.SetHoles.md), this method does not update LOD information for the Terrain, or any tree/vegetation objects; this means that some tree/vegetation objects might still be present over holes, but makes the method fast enough to be used in interactive editing scenarios. After modifications to the Terrain are complete - for example, when the user releases the mouse button - call [TerrainData.SyncTexture](TerrainData.SyncTexture.md) and use [TerrainData.HolesTextureName](TerrainData.HolesTextureName.md) as a Texture name to update all LOD and vegetation information.
