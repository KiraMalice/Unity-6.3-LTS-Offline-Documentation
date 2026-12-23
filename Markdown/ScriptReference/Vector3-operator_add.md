---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-operator_add.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-operator_add.html"
source_sha256: d1ea4a783c971de35c89352931dd30016100ba210a4bc4a61cd6b97e551f095d
---

# [Vector3](Vector3.md).operator +

## Declaration

```csharp
public static Vector3 operator +(Vector3 a,
Vector3 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The left operand of the addition. |
| b | The right operand of the addition. |

### Returns

**Vector3**
A Vector3 initialized with the component-wise sum of the left and right operands.

### Description

Adds two three-dimensional vectors with component-wise addition.

Adds corresponding x,y,z components of the left and right Vector3 operands and returns a Vector3 initialized with those component sums as the result.

```csharp
// prints (5.0,7.0,9.0)

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        print(new Vector3(1, 2, 3) + new Vector3(4, 5, 6));
    }
}
```
