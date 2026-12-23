---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Distance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Distance.html"
source_sha256: 76fc74d975266523fdeb6c3c373e98384e4e8dbb2a831068389053bb1b00e971
---

# [Vector3](Vector3.md).Distance

## Declaration

```csharp
public static float Distance(Vector3 a,
Vector3 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first three-dimensional point as a Vector3. |
| b | The second three-dimensional point as a Vector3. |

### Returns

**float**
The scalar distance between points `a` and `b`.

### Description

Calculates the distance between two three-dimensional points.

This method calculates the shortest distance between the two input points. Both points should be defined in the same coordinate space. `Vector3.Distance(a,b)` returns the same result as `(a-b).magnitude`. The resulting value is always >= 0.

```csharp
using UnityEngine;

public class Vector3DistanceExample : MonoBehaviour
{
    // the first point is this transform's position
    public Transform other;

    void Start()
    {
        if (other)
        {
            // the second point is the position of the MonoBehaviour's transform
            float dist = Vector3.Distance(other.position, transform.position);
            print("Distance to other: " + dist);
        }
    }
}
```
