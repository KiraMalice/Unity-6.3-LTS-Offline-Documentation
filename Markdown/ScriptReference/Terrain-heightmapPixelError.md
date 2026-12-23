---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-heightmapPixelError.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-heightmapPixelError.html"
source_sha256: db51e94c21985095de8f83b1cde1e079c68a0dd248375b3abaaaf9ab431109c1
---

# [Terrain](Terrain.md).heightmapPixelError

## Declaration

```csharp
public float heightmapPixelError;
```

### Description

An approximation of how many pixels the terrain will pop in the worst case when switching lod.

A higher value reduces the number of polygons drawn.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.heightmapPixelError = 10;
    }
}
```
