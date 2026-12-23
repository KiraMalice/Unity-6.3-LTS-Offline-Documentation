---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Scale.html"
source_sha256: cd898fed9e751c5dac01779cfd8abeb5ae87e01418db2e535142d5f30ad39ac7
---

# [Vector2](Vector2.md).Scale

## Declaration

```csharp
public static Vector2 Scale(Vector2 a,
Vector2 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to multiply by `b`. |
| b | The vector to multiply by `a`. |

### Returns

**Vector2**
A component of `a` multiplied by the same component of `b`.

### Description

Multiplies two vectors component-wise.

Every component in the result is a component of `a` multiplied by the same component of `b`.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        // prints (2.0,6.0)
        print(Vector2.Scale(new Vector2(1, 2), new Vector2(2, 3)));
    }
}
```

---

## Declaration

```csharp
public void Scale(Vector2 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | The vector to multiply this vector by, component by component. |

### Description

Multiplies every component of this vector by the same component of `scale`.
