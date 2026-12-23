---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Cloth-useGravity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Cloth-useGravity.html"
source_sha256: 39d2aee9315bb3cbe2d7e213181d04329cbb724bc011ed5ce2f8207c559ec383
---

# [Cloth](Cloth.md).useGravity

[Switch to Manual](../Manual/class-Cloth.md "Go to Cloth Component in the Manual")

## Declaration

```csharp
public bool useGravity;
```

### Description

Should gravity affect the cloth simulation?

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Dont use gravity on this cloth regardless if is Interactive or Skinned.
        transform.GetComponent<Cloth>().useGravity = false;
    }
}
```
