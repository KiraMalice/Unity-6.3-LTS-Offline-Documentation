---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-treeMaximumFullLODCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-treeMaximumFullLODCount.html"
source_sha256: 2706968b7213be4617fbbee555857b2ab3ad502ecca883354396f08e7c23c7e0
---

# [Terrain](Terrain.md).treeMaximumFullLODCount

## Declaration

```csharp
public int treeMaximumFullLODCount;
```

### Description

Maximum number of trees rendered at full LOD.

This is an easy setting to prevent too many trees being rendered at too high resolution in dense forests.
Since there will be no fade if `treeMaximumFullLODCount` is exceeded you should tweak the `treeBillboardDistance` to
not include unnecessary trees that are not being seen but, still rendered.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.treeMaximumFullLODCount = 200;
    }
}
```
