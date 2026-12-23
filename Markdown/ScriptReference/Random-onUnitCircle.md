---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-onUnitCircle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-onUnitCircle.html"
source_sha256: ca42174d4a2e28296bdd361e757a7e81248581a875c8338d9e7b2767a139adbd
---

# [Random](Random.md).onUnitCircle

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Vector2 onUnitCircle;
```

### Description

Returns a random point on the circumference of a circle with radius 1.0 (Read Only).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Sets the Rigidbody2D velocity to 10 and in a random 2D direction.

        GetComponent<Rigidbody2D>().linearVelocity = Random.onUnitCircle * 10;
    }
}
```
