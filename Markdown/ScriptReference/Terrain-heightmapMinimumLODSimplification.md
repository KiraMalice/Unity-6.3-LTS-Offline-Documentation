---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-heightmapMinimumLODSimplification.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-heightmapMinimumLODSimplification.html"
source_sha256: aec4a6d7a091c39d97d58c8cb18e68ba84fddbae7d67b2e509c047a87e6dae85
---

# [Terrain](Terrain.md).heightmapMinimumLODSimplification

## Declaration

```csharp
public int heightmapMinimumLODSimplification;
```

### Description

Limits how simplified the rendered terrain can be.

Sets the lowest level of simplification for the Terrain. Also affects areas that are outside of the camera frustum. Use this property to correct a situation where Terrain that is outside of the camera's view casts an overly simplified shadow inside the camera's view.
A value of 0 means there's no limit on reducing the Terrain's level of detail. Each increment of the value quadruples the minimum number of triangles used to render the Terrain. A high value can reduce performance because of high culling time.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.heightmapMinimumLODSimplification = 2;
    }
}
```
