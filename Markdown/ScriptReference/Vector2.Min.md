---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Min.html"
source_sha256: f3744e6f1f8900f54e06e30b2721bb2f07f5ccf20caa96da453fd3b146d913ba
---

# [Vector2](Vector2.md).Min

## Declaration

```csharp
public static Vector2 Min(Vector2 lhs,
Vector2 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Returns

**Vector2**
A vector that is made from the smallest components of two vectors.

### Description

Creates a vector that is made from the smallest components of two vectors.

Additional resources: [Max](Vector2.Max.md) function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector2 a = new Vector2(1, 3);
        Vector2 b = new Vector2(4, 2);
        print(Vector2.Min(a, b)); // prints (1.0,2.0)
    }
}
```
