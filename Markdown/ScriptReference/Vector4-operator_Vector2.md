---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4-operator_Vector2.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4-operator_Vector2.html"
source_sha256: 5e5a50c22b9d5798753af1041835828830d603506d3c7a73263ed5bbcb3c3df3
---

# [Vector4](Vector4.md).Vector4

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| v | The Vector2 to convert. |

### Description

Converts a [Vector2](Vector2.md) to a Vector4.

Vector2s can be implicitly converted to Vector4 (z and w are set to zero in the result).

```csharp
using UnityEngine;
using System.Collections.Generic;


public class ExampleScript : MonoBehaviour
{
    void Start()
    {
        Renderer renderer = GetComponent<Renderer>();

        // Shader vectors are always defined as Vector4.
        // The value here is converted to a Vector4 from a Vector2.
        renderer.material.SetVector("_SomeVariable", Vector2.one);
    }
}
```
