---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Max.html"
source_sha256: b117c1ca21b7a80bea771c8f09a92581cc36b760a7b0ab75f3066ec873728132
---

# [Vector2](Vector2.md).Max

## Declaration

```csharp
public static Vector2 Max(Vector2 lhs,
Vector2 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Returns

**Vector2**
A vector that is made from the largest components of two vectors.

### Description

Creates a vector that is made from the largest components of two vectors.

Additional resources: [Min](Vector2.Min.md) function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector2 a = new Vector2(1, 3);
        Vector2 b = new Vector2(4, 2);
        print(Vector2.Max(a, b)); // prints (4.0,3.0)
    }
}
```
