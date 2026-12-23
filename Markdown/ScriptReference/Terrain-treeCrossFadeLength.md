---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-treeCrossFadeLength.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-treeCrossFadeLength.html"
source_sha256: 7837606c5d95a52e9cee55b16dc6622faa42afc2fef85f79f617ed6edc7134e3
---

# [Terrain](Terrain.md).treeCrossFadeLength

## Declaration

```csharp
public float treeCrossFadeLength;
```

### Description

Total distance delta that trees will use to transition from billboard orientation to mesh orientation.

Decreasing this value makes the transition happen faster.
Setting it to 0 will produce a visible pop when switching from mesh to billboard representation.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.treeCrossFadeLength = 20;
    }
}
```
