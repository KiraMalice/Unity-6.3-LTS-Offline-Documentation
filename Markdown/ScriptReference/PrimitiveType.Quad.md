---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrimitiveType.Quad.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrimitiveType.Quad.html"
source_sha256: 9592e1593fde0c21bc5e5dd8fe57eb1f3149a92e13f085fc1750acab9a60549d
---

# [PrimitiveType](PrimitiveType.md).Quad

## Declaration

```csharp

```

### Description

A quad primitive.

Additional resources: [GameObject.CreatePrimitive](GameObject.CreatePrimitive.md).

```csharp
using UnityEngine;
using System.Collections;

// Creates a quad primitive

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject quad = GameObject.CreatePrimitive(PrimitiveType.Quad);
    }
}
```
