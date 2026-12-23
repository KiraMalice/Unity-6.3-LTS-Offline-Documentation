---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-heightmapMaximumLOD.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-heightmapMaximumLOD.html"
source_sha256: 33b2e65cc72e1edf342f0489c9fadc3e6be2e8bc1a9ceb8c3fa07758041da7a6
---

# [Terrain](Terrain.md).heightmapMaximumLOD

## Declaration

```csharp
public int heightmapMaximumLOD;
```

### Description

Limits the Terrain's maximum rendering resolution.

Use on low-end graphics cards to block the highest level of detail for Terrain.
A value of 0 for this property allows the terrain to be shown at the highest detail. A value of 1 reduces the maximum triangle count to one-fourth of its current value and halves the width and height of the heightmap resolution.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.heightmapMaximumLOD = 1;
    }
}
```
