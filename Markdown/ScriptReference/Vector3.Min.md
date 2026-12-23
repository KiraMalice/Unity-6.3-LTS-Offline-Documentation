---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Min.html"
source_sha256: 2fb3207a0355714a3b5c47fbd28c1ddec5357313b26cb8715a1ec7de060af82a
---

# [Vector3](Vector3.md).Min

## Declaration

```csharp
public static Vector3 Min(Vector3 lhs,
Vector3 rhs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lhs | The first vector to check. |
| rhs | The second vector to check. |

### Returns

**Vector3**
A vector that is made from the smallest components of two vectors.

### Description

Creates a vector that is made from the smallest components of two vectors.

Additional resources: [Max](Vector3.Max.md) function.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector3 a = new Vector3(1, 2, 3);
    public Vector3 b = new Vector3(4, 3, 2);

    void Example()
    {
        print(Vector3.Min(a, b));     // prints (1.0f, 2.0f, 2.0f)
    }
}
```
