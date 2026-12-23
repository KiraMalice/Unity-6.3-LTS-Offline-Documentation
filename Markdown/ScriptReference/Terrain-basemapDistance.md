---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-basemapDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-basemapDistance.html"
source_sha256: 84bb98794178f697b0496c074e81e22ea6cfeee845db674ca657f827bb9dbbaf
---

# [Terrain](Terrain.md).basemapDistance

## Declaration

```csharp
public float basemapDistance;
```

### Description

Heightmap patches beyond basemap distance will use a precomputed low res basemap.

This improves performance for far away patches. Close up Unity renders the heightmap using splat maps by blending between
any amount of provided terrain textures.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.basemapDistance = 100;
    }
}
```
