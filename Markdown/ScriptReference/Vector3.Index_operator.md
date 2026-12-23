---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector3.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector3.Index_operator.html"
source_sha256: 9328d01639812859e1bb45ffab54d356842876947dae23f4a4b0791da3817637
---

# [Vector3](Vector3.md).this[int]

## Declaration

```csharp
public float this[int];
```

### Description

Access the x, y, z components using [0], [1], [2] respectively.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Vector3 p;

    void Example()
    {
        // set p.y as 5.0f
        p[1] = 5.0f;
    }
}
```
