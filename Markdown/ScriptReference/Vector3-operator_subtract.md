---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-operator_subtract.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-operator_subtract.html"
source_sha256: 2cd99823c38730b059671d6d59ab68a54b75ec64e74306defcba9f1c20acd20e
---

# [Vector3](Vector3.md).operator -

## Declaration

```csharp
public static Vector3 operator -(Vector3 a,
Vector3 b);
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
// prints (-5.0,-3.0,-1.0)

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        print(new Vector3(1, 2, 3) - new Vector3(6, 5, 4));
    }
}
```

---

## Declaration

```csharp
public static Vector3 operator -(Vector3 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to negate. |

### Description

Negates a vector.

Each component in the result is negated.

```csharp
// prints (-1.0f, -2.0f, -3.0f)

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        print(-new Vector3(1.0f, 2.0f, 3.0f));
    }
}
```
