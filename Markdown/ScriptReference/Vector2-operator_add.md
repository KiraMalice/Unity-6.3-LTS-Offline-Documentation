---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_add.html"
source_sha256: 5f62f87ece9edd8893164c2d151a27b6bbdb53358725bc32b781c93f31c45135
---

# [Vector2](Vector2.md).operator +

## Declaration

```csharp
public static Vector2 operator +(Vector2 a,
Vector2 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to add. |
| b | The second vector to add. |

### Description

Adds two vectors.

Adds corresponding components together.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        print(new Vector2(1, 2) + new Vector2(2, 3));
    }
}
```
