---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Max.html"
source_sha256: c3c88ab248161d2d61714e60d8691ab34763f6bb925b551cc5753590d2116ec6
---

# [Vector4](Vector4.md).Max

## Declaration

```csharp
public static Vector4 Max(Vector4 lhs,
Vector4 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Returns

**Vector4**
A vector that is made from the largest components of the given vectors.

### Description

Creates a vector that is made from the largest components of two vectors.

Additional resources: [Min](Vector4.Min.md) function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector4 a = new Vector4(1, 2, 3, 5);
        Vector4 b = new Vector4(4, 3, 2, 0);
        print(Vector4.Max(a, b)); // prints (4.0,3.0,3.0,5.0)
    }
}
```
