---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Max.html"
source_sha256: 4bf0f613e8d293184286dac83f2046095264b322afae6b1364897ae29accc57d
---

# [Vector3](Vector3.md).Max

## Declaration

```csharp
public static Vector3 Max(Vector3 lhs,
Vector3 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to check. |
| rhs | The second vector to check. |

### Returns

**Vector3**
A vector that is made from the largest components of two vectors.

### Description

Creates a vector that is made from the largest components of two vectors.

Additional resources: [Min](Vector3.Min.md) function.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector3 a = new Vector3(1, 2, 3);
    public Vector3 b = new Vector3(4, 3, 2);

    void Example()
    {
        print(Vector3.Max(a, b)); // prints (4.0f, 3.0f, 3.0f)
    }
}
```
