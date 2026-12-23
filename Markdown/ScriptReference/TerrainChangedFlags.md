---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainChangedFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainChangedFlags.html"
source_sha256: d8e503fab70ab21738ccb132c03055486d94c30c792bc1407da2adb28d6f73a8
---

# TerrainChangedFlags

enumeration

## Declaration

```csharp

```

### Description

Indicate the types of changes to the terrain in OnTerrainChanged callback.

Use bitwise AND to detect multiple changes.

```csharp
using UnityEngine;

[ExecuteInEditMode]
public class DetectTerrainChanges : MonoBehaviour
{
    void OnTerrainChanged(TerrainChangedFlags flags)
    {
        if ((flags & TerrainChangedFlags.Heightmap) != 0)
        {
            Debug.Log("Heightmap changes");
        }

        if ((flags & TerrainChangedFlags.DelayedHeightmapUpdate) != 0)
        {
            Debug.Log("Heightmap painting");
        }

        if ((flags & TerrainChangedFlags.TreeInstances) != 0)
        {
            Debug.Log("Tree changes");
        }
    }
}
```

The above example shows how you can detect terrain changes by using OnTerrainChanged callback and TerrainChangedFlags enum.

### Properties

| Property | Description |
| --- | --- |
| [Heightmap](TerrainChangedFlags.Heightmap.md) | Indicates a change to the heightmap data. |
| [TreeInstances](TerrainChangedFlags.TreeInstances.md) | Indicates a change to the tree data. |
| [DelayedHeightmapUpdate](TerrainChangedFlags.DelayedHeightmapUpdate.md) | Indicates a change to the heightmap data without computing LOD. |
| [FlushEverythingImmediately](TerrainChangedFlags.FlushEverythingImmediately.md) | Indicates that a change was made to the terrain that was so significant that the internal rendering data need to be flushed and recreated. |
| [RemoveDirtyDetailsImmediately](TerrainChangedFlags.RemoveDirtyDetailsImmediately.md) | Indicates a change to the detail data. |
| [HeightmapResolution](TerrainChangedFlags.HeightmapResolution.md) | Indicates a change to the heightmap resolution. |
| [Holes](TerrainChangedFlags.Holes.md) | Indicates a change to the Terrain holes data. |
| [DelayedHolesUpdate](TerrainChangedFlags.DelayedHolesUpdate.md) | Indicates a change to the Terrain holes data, which doesn't include LOD calculations and tree/vegetation updates. |
| [WillBeDestroyed](TerrainChangedFlags.WillBeDestroyed.md) | Indicates that the TerrainData object is about to be destroyed. |
