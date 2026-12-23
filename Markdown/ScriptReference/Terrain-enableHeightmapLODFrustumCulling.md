---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-enableHeightmapLODFrustumCulling.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-enableHeightmapLODFrustumCulling.html"
source_sha256: b79470573ac9150eb9068ce54dddd089197568c5e7fa312573522902ecd4b0cf
---

# [Terrain](Terrain.md).enableHeightmapLODFrustumCulling

## Declaration

```csharp
public bool enableHeightmapLODFrustumCulling;
```

### Description

Controls frustum culling for the terrain heightmap LOD system.

When enabled (the default), terrain patches outside the camera frustum are simplified aggressively, which reduces heightmap tessellation cost.  
  
When disabled, terrain is tessellated based on camera distance and pixel error only, regardless of whether it is visible.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Note: disabling this increases heightmap tessellation cost for off-screen terrain.
        foreach (var terrain in Terrain.activeTerrains)
            terrain.enableHeightmapLODFrustumCulling = false;
    }
}
```
