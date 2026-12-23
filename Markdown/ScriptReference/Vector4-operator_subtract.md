---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_subtract.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_subtract.html"
source_sha256: 696f00f8da571715420d2d5cba820da9c4afa01aff64b0d6a172c31cf039a6f9
---

# [Vector4](Vector4.md).operator -

## Declaration

```csharp
public static Vector4 operator -(Vector4 a,
Vector4 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to subtract `b` from. |
| b | The vector to subtract from `a`. |

### Description

Subtracts one vector from another.

Subtracts each component of `b` from `a`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // prints (-5.0,-3.0,-1.0,1.0)
        print(new Vector4(1, 2, 3, 4) - new Vector4(6, 5, 4, 3));
    }
}
```

---

## Declaration

```csharp
public static Vector4 operator -(Vector4 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to negate. |

### Description

Negates a vector.

Each component in the result is negated.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // prints (-1.0,-2.0,-3.0,-4.0)
        print(-new Vector4(1, 2, 3, 4));
    }
}
```
