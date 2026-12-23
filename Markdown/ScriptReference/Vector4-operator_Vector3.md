---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_Vector3.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_Vector3.html"
source_sha256: 67ea24a541d467714f8d5a8457fa2378dafb2cc6141afd6806f2f06139726073
---

# [Vector4](Vector4.md).Vector4

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector3 to convert. |

### Description

Converts a [Vector3](Vector3.md) to a Vector4.

Vector3s can be implicitly converted to Vector4 (w is set to zero in the result).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        // color as a Vector3 (red, green, blue)
        Vector3 color = new Vector3(1.0f, 0.25f, 0f);

        // This converts the Vector3 to a Vector4 with the w parameter set to 0
        Vector4 colorWithOpacity = color;
        // set the opacity in the w parameter
        colorWithOpacity.w = 0.75f;
    }
}
```
