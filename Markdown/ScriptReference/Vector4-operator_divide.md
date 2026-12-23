---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_divide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_divide.html"
source_sha256: 2357ea10db83699c05784fb8adff8cfb15da65fedf4bf7b6705b80982936d22c
---

# [Vector4](Vector4.md).operator /

## Declaration

```csharp
public static Vector4 operator /(Vector4 a,
float d);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to divide. |
| d | The number to divide by. |

### Description

Divides a vector by a number.

Divides each component of `a` by a number `d`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        //Prints (0.5, 1.0, 1.5, 2.5)
        print(new Vector4(1, 2, 3, 5) / 2);
    }
}
```
