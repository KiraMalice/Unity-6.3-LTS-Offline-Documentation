---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-detailObjectDensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-detailObjectDensity.html"
source_sha256: f51a9d098cd1a874a47f40c1ff28625b4a7745334c204aba740e3fd97ce8e10e
---

# [Terrain](Terrain.md).detailObjectDensity

## Declaration

```csharp
public float detailObjectDensity;
```

### Description

Density of detail objects.

This number goes from 0.0 to 1.0, with 1.0 being the original density, and lower numbers
resulting in less detail objects being rendered.  
  
Additional resources: [detailObjectDistance](Terrain-detailObjectDistance.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.detailObjectDensity = 0.5f;
    }
}
```
