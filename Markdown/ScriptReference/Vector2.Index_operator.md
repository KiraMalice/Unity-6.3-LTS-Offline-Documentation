---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Vector2.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Vector2.Index_operator.html"
source_sha256: f79b52bc013cfec46d292b51f82ca7731121cf7cb2421460120bfbbd838ff673
---

# [Vector2](Vector2.md).this[int]

## Declaration

```csharp
public float this[int];
```

### Description

Access the `x` or `y` component using [0] or [1] respectively.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Vector2 p = new Vector2();
        p[1] = 5; // the same as p.y = 5
    }
}
```
