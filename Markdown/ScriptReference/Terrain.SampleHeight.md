---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain.SampleHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain.SampleHeight.html"
source_sha256: 8d5321bd89aeac5d0b9ac8adcb092af1ccfcdc2e69d90715ab78161fa8444c30
---

# [Terrain](Terrain.md).SampleHeight

## Declaration

```csharp
public float SampleHeight(Vector3 worldPosition);
```

### Description

Samples the height at the given position defined in world space, relative to the Terrain space.

This method automatically clamps the world position to the Terrain boundaries.

```csharp
using UnityEngine;

public class ExampleScript : MonoBehaviour
{
    void LateUpdate()
    {
        Vector3 pos = transform.position;
        pos.y = Terrain.activeTerrain.SampleHeight(transform.position);
        transform.position = pos;
    }
}
```
