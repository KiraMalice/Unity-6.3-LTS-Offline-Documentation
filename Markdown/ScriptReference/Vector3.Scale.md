---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Scale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Scale.html"
source_sha256: f66942c05ca5228019843620540b1004072af537b8ae9d40dd4ad59611cc4f75
---

# [Vector3](Vector3.md).Scale

## Declaration

```csharp
public static Vector3 Scale(Vector3 a,
Vector3 b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first vector to multiply. |
| b | The second vector to multiply. |

### Returns

**Vector3**
A component of `a` multiplied by the same component of `b`.

### Description

Multiplies two vectors component-wise.

Every component in the result is a component of `a` multiplied by the same component of `b`.

```csharp
// Calculate the two vectors generating a result.
// This will compute Vector3(2, 6, 12)

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        print(Vector3.Scale(new Vector3(1, 2, 3), new Vector3(2, 3, 4)));
    }
}
```

---

## Declaration

```csharp
public void Scale(Vector3 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | The vector to multiply by. |

### Description

Multiplies every component of this vector by the same component of `scale`.
