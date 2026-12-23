---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-treeDistance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-treeDistance.html"
source_sha256: 3baf711e062090401cda085f3918e0e73b991daf256818781a111b6a8063fa6e
---

# [Terrain](Terrain.md).treeDistance

## Declaration

```csharp
public float treeDistance;
```

### Description

The maximum distance at which trees are rendered.

The higher this is, the further the distance trees can be seen and the slower it will run.  
  
Additional resources: [Terrain.treeBillboardDistance](Terrain-treeBillboardDistance.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.treeDistance = 2000;
    }
}
```
