---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Scale.html"
source_sha256: 1dffae26090c947225b0f76febf19e7362018f7133d69b30e0f102868b85f8fd
---

# [Vector4](Vector4.md).Scale

## Declaration

```csharp
public static Vector4 Scale(Vector4 a,
Vector4 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to multiply. |
| b | The second vector to multiply. |

### Returns

**Vector4**
A vector in which each component is the product of the corresponding components of `a` and `b`.

### Description

Multiplies two vectors component-wise.

Every component in the result is a component of `a` multiplied by the same component of `b`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // prints (2.0,6.0,12.0,20.0)
        print(Vector4.Scale(new Vector4(1, 2, 3, 4), new Vector4(2, 3, 4, 5)));
    }
}
```

---

## Declaration

```csharp
public void Scale(Vector4 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | The vector to multiply this vector by, component by component. |

### Description

Multiplies every component of this vector by the same component of `scale`.
