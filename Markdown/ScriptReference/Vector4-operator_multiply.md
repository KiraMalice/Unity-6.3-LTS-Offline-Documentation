---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_multiply.html"
source_sha256: 941a9b4337e2d7bb97ceb438c2897efb61e6f0155329f6793959604e1ce34a41
---

# [Vector4](Vector4.md).operator \*

## Declaration

```csharp
public static Vector4 operator *(Vector4 a,
float d);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to multiply. |
| d | The number to multiply by. |

### Description

Multiplies a vector by a number.

Multiplies each component of `a` by a number `d`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // make the vector twice longer: prints (2.0,4.0,6.0,8.0)
        print(new Vector4(1, 2, 3, 4) * 2.0f);
    }
}
```

---

## Declaration

```csharp
public static Vector4 operator *(float d,
Vector4 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| d | The number to multiply. |
| a | The vector to multiply by. |

### Description

Multiplies a number by a vector.

Multiplies number `d` by each component of `a`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // make the vector twice longer: prints (2.0,4.0,6.0,8.0)
        print(2.0f * new Vector4(1, 2, 3, 4));
    }
}
```
