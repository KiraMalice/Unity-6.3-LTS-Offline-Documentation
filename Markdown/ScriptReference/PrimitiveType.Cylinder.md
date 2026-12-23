---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrimitiveType.Cylinder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrimitiveType.Cylinder.html"
source_sha256: 4ea1f0d3913ec2511f300acf9de230b644a503d54ead23a453da4e45356f2d34
---

# [PrimitiveType](PrimitiveType.md).Cylinder

## Declaration

```csharp

```

### Description

A cylinder primitive.

Additional resources: [GameObject.CreatePrimitive](GameObject.CreatePrimitive.md).

```csharp
using UnityEngine;
using System.Collections;

// Creates a cylinder primitive

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject cylinder = GameObject.CreatePrimitive(PrimitiveType.Cylinder);
    }
}
```
