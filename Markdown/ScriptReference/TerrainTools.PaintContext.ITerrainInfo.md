---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.PaintContext.ITerrainInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.PaintContext.ITerrainInfo.html"
source_sha256: 44d5717641cfd30169b679b6cf5a26399434fe5a60e01a9ca4f5f297e40aed32
---

# ITerrainInfo

interface in
UnityEngine.TerrainTools

## Declaration

```csharp

```

### Description

Interface that conveys information about a Terrain within the PaintContext area.

### Properties

| Property | Description |
| --- | --- |
| [clippedPCPixels](TerrainTools.PaintContext.ITerrainInfo-clippedPCPixels.md) | PaintContext.pixelRect, clipped to this Terrain, in PaintContext pixel coordinates. (Read Only) |
| [clippedTerrainPixels](TerrainTools.PaintContext.ITerrainInfo-clippedTerrainPixels.md) | PaintContext.pixelRect, clipped to this Terrain, in Terrain pixel coordinates. (Read Only) |
| [gatherEnable](TerrainTools.PaintContext.ITerrainInfo-gatherEnable.md) | Controls gathering from this Terrain within the PaintContext. The default is true. |
| [paddedPCPixels](TerrainTools.PaintContext.ITerrainInfo-paddedPCPixels.md) | Use this property to fill empty regions in PaintContext. It is the same as clippedPCPixels with padding around unconnected Terrain edges. (Read Only) |
| [paddedTerrainPixels](TerrainTools.PaintContext.ITerrainInfo-paddedTerrainPixels.md) | Use this property to fill empty regions in PaintContext. It is the same as clippedTerrainPixels with padding around unconnected Terrain edges. (Read Only) |
| [scatterEnable](TerrainTools.PaintContext.ITerrainInfo-scatterEnable.md) | Controls scattering to this Terrain within the PaintContext. The default is true. |
| [terrain](TerrainTools.PaintContext.ITerrainInfo-terrain.md) | The Terrain represented by this context. (Read Only) |
| [userData](TerrainTools.PaintContext.ITerrainInfo-userData.md) | Modify this value, if required, to store and retrieve values relevant to the PaintContext operation. |
