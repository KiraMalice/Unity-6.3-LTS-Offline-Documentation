---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrimitiveType.Sphere.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrimitiveType.Sphere.html"
source_sha256: 467aea1d02f257576c8219f95a35d20fe0e6ebcf2d0714cf20f408860a865707
---

# [PrimitiveType](PrimitiveType.md).Sphere

## Declaration

```csharp

```

### Description

A sphere primitive.

Additional resources: [GameObject.CreatePrimitive](GameObject.CreatePrimitive.md).

```csharp
using UnityEngine;
using System.Collections;

// Creates a sphere primitive

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject sphere = GameObject.CreatePrimitive(PrimitiveType.Sphere);
    }
}
```
