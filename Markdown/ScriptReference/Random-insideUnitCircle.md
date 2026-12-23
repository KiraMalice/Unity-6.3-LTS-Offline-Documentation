---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-insideUnitCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-insideUnitCircle.html"
source_sha256: e99329568a280f84332468157ba8736483de9de771f4e7e434f441ae64ac00e8
---

# [Random](Random.md).insideUnitCircle

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Vector2 insideUnitCircle;
```

### Description

Returns a random point inside or on a circle with radius 1.0 (Read Only).

Note that the probability space includes the perimeter of the circle because [value](Random-value.md), which is inclusive to 1.0, is used to acquire a random radius.

```csharp
using UnityEngine;

public class ScriptExample : MonoBehaviour
{
    void Start()
    {
        // Sets the position to be somewhere inside a circle
        // with radius 5 and the center at zero. Note that
        // assigning a Vector2 to a Vector3 is fine - it will
        // just set the X and Y values.
        transform.position = Random.insideUnitCircle * 5;
    }
}
```
