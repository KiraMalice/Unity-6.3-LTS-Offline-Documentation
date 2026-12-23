---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.GetActiveTerrains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.GetActiveTerrains.html"
source_sha256: b37066512c4348d2704bfbfe39bff0f4ed0a39ebfe957659ec7777c5fceb416e
---

# [Terrain](Terrain.md).GetActiveTerrains

## Declaration

```csharp
public static void GetActiveTerrains(List<Terrain> terrainList);
```

### Parameters

| Parameter | Description |
| --- | --- |
| activeTerrainsList | A List of Terrains this function populates with the active Terrains in the Scene. |

### Description

Populates a List of Terrains with the active Terrains in the Scene.

This function differs from [Terrain.activeTerrains](Terrain-activeTerrains.md) in that it gives you control of memory allocation. Additional resources: [Terrain.activeTerrains](Terrain-activeTerrains.md).
