---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-operator_divide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-operator_divide.html"
source_sha256: 0891679a4ae8edfa52f0c4a04672199944bb062f5e300c02a913b11ded9f1c58
---

# [Vector3](Vector3.md).operator /

## Declaration

```csharp
public static Vector3 operator /(Vector3 a,
float d);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to divide by `d`. |
| d | The number to divide by. |

### Description

Divides a vector by a number.

Divides each component of `a` by a number `d`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // make the vector twice shorter: prints (0.5,1.0,1.5)
        print(new Vector3(1, 2, 3) / 2.0F);
    }
}
```
