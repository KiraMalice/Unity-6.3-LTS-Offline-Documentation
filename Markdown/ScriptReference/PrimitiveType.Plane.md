---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrimitiveType.Plane.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrimitiveType.Plane.html"
source_sha256: 49010ba3d3cd8351256fbedf4a5e3137c26db2a292f7528debb31d03f1f3e3d0
---

# [PrimitiveType](PrimitiveType.md).Plane

## Declaration

```csharp

```

### Description

A plane primitive.

Additional resources: [GameObject.CreatePrimitive](GameObject.CreatePrimitive.md).

```csharp
using UnityEngine;
using System.Collections;

// Creates a plane primitive

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject plane = GameObject.CreatePrimitive(PrimitiveType.Plane);
    }
}
```
