---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2-operator_multiply.html"
source_sha256: 8b8299e02f72a40d7847954dadb1052698d30c99c05f122f8be83fe1bc49b5ae
---

# [Vector2](Vector2.md).operator \*

## Declaration

```csharp
public static Vector2 operator *(Vector2 a,
float d);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to multiply by. |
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
        // make the vector twice longer: prints (2.0,4.0)
        print(new Vector2(1, 2) * 2.0f);
    }
}
```

---

## Declaration

```csharp
public static Vector2 operator *(float d,
Vector2 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| d | The number to multiply by. |
| a | The vector to multiply by. |

### Description

Multiplies a vector by a number.

Multiplies each component of `a` by a number `d`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // make the vector twice longer: prints (2.0,4.0)
        print(2.0f * new Vector2(1, 2));
    }
}
```

---

## Declaration

```csharp
public static Vector2 operator *(Vector2 a,
Vector2 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to multiply. |
| b | The second vector to multiply. |

### Description

Multiplies a vector by another vector.

Multiplies each component of `a` by its matching component from `b`.
