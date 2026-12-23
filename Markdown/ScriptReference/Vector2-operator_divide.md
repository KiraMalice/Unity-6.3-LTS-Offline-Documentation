---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_divide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_divide.html"
source_sha256: 17139f4511a2f2d06ab638c9256d881e86b95910be354fb23820cc6d4e3ad702
---

# [Vector2](Vector2.md).operator /

## Declaration

```csharp
public static Vector2 operator /(Vector2 a,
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
        // make the vector twice shorter: prints (0.5,1.0)
        print(new Vector2(1, 2) / 2.0f);
    }
}
```

---

## Declaration

```csharp
public static Vector2 operator /(Vector2 a,
Vector2 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to divide. |
| b | The vector to divide by. |

### Description

Divides a vector by another vector.

Divides each component of `a` by its matching component from `b`.
