---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector4.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector4.Index_operator.html"
source_sha256: 8fbaef0b08c8788e82b1c15262ba29ea1fd8fc6bb5bc22c4937a3a538960c92c
---

# [Vector4](Vector4.md).this[int]

## Declaration

```csharp
public float this[int];
```

### Description

Access the x, y, z, w components using [0], [1], [2], [3] respectively.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector4  p = new Vector4();
        p[3] = 5; // the same as p.w = 5
    }
}
```
