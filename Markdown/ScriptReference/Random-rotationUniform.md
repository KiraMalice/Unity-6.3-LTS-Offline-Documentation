---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Random-rotationUniform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Random-rotationUniform.html"
source_sha256: 9e8df44ca958df2e81ac3121751a2530740a8dfbf3a6e2636198327d80844d70
---

# [Random](Random.md).rotationUniform

[Switch to Manual](../Manual/class-Random.md "Go to Random Component in the Manual")

## Declaration

```csharp
public static Quaternion rotationUniform;
```

### Description

Returns a random rotation with uniform distribution (Read Only).

Employs [Hopf fibration](https://en.wikipedia.org/wiki/Hopf_fibration) to return a random [Quaternion](Quaternion.md) within a uniformly distributed selection space. Gives higher quality results compared to the more naive approach employed by [rotation](Random-rotation.md), though at a 40% performance cost.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Sets a random orientation for the object.
        transform.rotation = Random.rotationUniform;
    }
}
```
