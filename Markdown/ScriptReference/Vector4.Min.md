---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Min.html"
source_sha256: 9dedcb389472f3e2d16c903111f3ab62556acae1d8cb02f5affdd9822a03f103
---

# [Vector4](Vector4.md).Min

## Declaration

```csharp
public static Vector4 Min(Vector4 lhs,
Vector4 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to compare. |
| rhs | The second vector to compare. |

### Returns

**Vector4**
A vector that is made from the smallest components of the given vectors.

### Description

Creates a vector that is made from the smallest components of two vectors.

Additional resources: [Max](Vector4.Max.md) function.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector4 a = new Vector4(1, 2, 3, 5);
        Vector4 b = new Vector4(4, 3, 2, 0);
        print(Vector4.Min(a, b)); // prints (1.0,2.0,2.0,0.0)
    }
}
```
