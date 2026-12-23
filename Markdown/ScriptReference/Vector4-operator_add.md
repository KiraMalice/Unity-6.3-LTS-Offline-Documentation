---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_add.html"
source_sha256: b84eae88bd0c7a5f0b2b19eade77d05aa4699c4577b851885de601d5839af6cc
---

# [Vector4](Vector4.md).operator +

## Declaration

```csharp
public static Vector4 operator +(Vector4 a,
Vector4 b);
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
        print(new Vector4(1, 2, 3, 4) + new Vector4(5, 6, 7, 8));
    }
}
```
