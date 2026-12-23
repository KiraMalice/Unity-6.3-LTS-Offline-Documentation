---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-operator_multiply.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-operator_multiply.html"
source_sha256: 6b6c17481d67af48d3ace5c94e8fa31c1bac31b1a0f0a12f06c9e9a4d023e0cb
---

# [Vector3](Vector3.md).operator \*

## Declaration

```csharp
public static Vector3 operator *(Vector3 a,
float d);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The vector to multiply by `d`. |
| d | The number to multiply `a` by. |

### Description

Multiplies a vector by a number.

Multiplies each component of `a` by a number `d`.

```csharp
// make the vector twice longer: prints (2.0,4.0,6.0)
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        print(new Vector3(1.0f, 2.0f, 3.0f) * 2.0f);
    }
}
```

---

## Declaration

```csharp
public static Vector3 operator *(float d,
Vector3 a);
```

### Parameters

| Parameter | Description |
| --- | --- |
| d | The number to multiply by `a`. |
| a | The vector to multiply `d` by. |

### Description

Multiplies a vector by a number.

Multiplies each component of `a` by a number `d`.

```csharp
// make the vector twice longer: prints (2.0f, 4.0f, 6.0f)

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        print(2.0f * new Vector3(1.0f, 2.0f, 3.0f));
    }
}
```
