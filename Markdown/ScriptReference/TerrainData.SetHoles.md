---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainData.SetHoles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainData.SetHoles.html"
source_sha256: dd9b328ffe570cd8093875b292807d713d5ac2df8a10b640b7bbc1b1a5801033
---

# [TerrainData](TerrainData.md).SetHoles

## Declaration

```csharp
public void SetHoles(int xBase,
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
  
This method recomputes all LOD and vegetation information for the Terrain on each call, which can be computationally expensive. In interactive editing scenarios, it might be better to call [TerrainData.SetHolesDelayLOD](TerrainData.SetHolesDelayLOD.md) instead, followed by [TerrainData.SyncTexture](TerrainData.SyncTexture.md) when the user completes an editing action.
