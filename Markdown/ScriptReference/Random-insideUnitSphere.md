---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-insideUnitSphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-insideUnitSphere.html"
source_sha256: d6455a84fd004d38aab617171c57a551d028977d11dca654922c512a2544ca15
---

# [Random](Random.md).insideUnitSphere

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Vector3 insideUnitSphere;
```

### Description

Returns a random point inside or on a sphere with radius 1.0 (Read Only).

Note that the probability space includes the surface of the sphere because [value](Random-value.md), which is inclusive to 1.0, is used to acquire a random radius.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Sets the position to be somewhere inside a sphere
        // with radius 5 and the center at zero.

        transform.position = Random.insideUnitSphere * 5;
    }
}
```
