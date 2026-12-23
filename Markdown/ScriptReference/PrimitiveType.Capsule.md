---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrimitiveType.Capsule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrimitiveType.Capsule.html"
source_sha256: 6d12e8f5f09e88b482a8b68f0f6800d1fd5a78f65cc9e622cab1614ec5b25733
---

# [PrimitiveType](PrimitiveType.md).Capsule

## Declaration

```csharp

```

### Description

A capsule primitive.

Additional resources: [GameObject.CreatePrimitive](GameObject.CreatePrimitive.md).

```csharp
using UnityEngine;
using System.Collections;

// Creates a capsule primitive

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        GameObject capsule = GameObject.CreatePrimitive(PrimitiveType.Capsule);
    }
}
```
