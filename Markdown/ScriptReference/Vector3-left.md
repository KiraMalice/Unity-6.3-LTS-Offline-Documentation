---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3-left.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3-left.html"
source_sha256: 1660a74fb238385a7543d70948b8b7ea4edbc01e186c7676aa3fd9f3a1b2b7cc
---

# [Vector3](Vector3.md).left

## Declaration

```csharp
public static Vector3 left;
```

### Description

Shorthand for writing `Vector3(-1, 0, 0)`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.position += Vector3.left * Time.deltaTime;
    }
}
```
