---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrimitiveType.Cube.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrimitiveType.Cube.html"
source_sha256: edbd1b13fb317d7bd7cdf160077f79fc5eee589d47c6b501d6a741247d6a2c21
---

# [PrimitiveType](PrimitiveType.md).Cube

## Declaration

```csharp

```

### Description

A cube primitive.

Additional resources: [GameObject.CreatePrimitive](GameObject.CreatePrimitive.md).

```csharp
using UnityEngine;
using System.Collections;

// Creates a cube primitive

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject cube = GameObject.CreatePrimitive(PrimitiveType.Cube);
    }
}
```
