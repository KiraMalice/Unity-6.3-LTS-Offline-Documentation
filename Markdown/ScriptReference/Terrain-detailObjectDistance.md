---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-detailObjectDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-detailObjectDistance.html"
source_sha256: 7a81b5d3aaea08d3e758c1035a55bf70e0a53b6c8ea64279eef00935f8092a94
---

# [Terrain](Terrain.md).detailObjectDistance

## Declaration

```csharp
public float detailObjectDistance;
```

### Description

Detail objects will be displayed up to this distance.

Additional resources: [detailObjectDensity](Terrain-detailObjectDensity.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.detailObjectDistance = 40;
    }
}
```
