---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.SetNeighbors.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.SetNeighbors.html"
source_sha256: 0c140d311809d4b544bd08be35b583f30e4d12a40173486af86ea4d30440f5ac
---

# [Terrain](Terrain.md).SetNeighbors

## Declaration

```csharp
public void SetNeighbors(Terrain left,
Terrain top,
Terrain right,
Terrain bottom);
```

### Parameters

| Parameter | Description |
| --- | --- |
| left | The Terrain tile to the left is in the negative X direction. |
| top | The Terrain tile to the top is in the positive Z direction. |
| right | The Terrain tile to the right is in the positive X direction. |
| bottom | The Terrain tile to the bottom is in the negative Z direction. |

### Description

Lets you set up the connection between neighboring Terrain tiles. This ensures LOD matches up on neighboring Terrain tiles.

Note that it isn't enough to call this function on one Terrain; you need to set the neighbors of each Terrain.
