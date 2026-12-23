---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color.Index_operator.html"
source_sha256: 5238ac1724a298ba8fae116c25f709be5110bf2d7d4bc02349ba6836e4d760da
---

# [Color](Color.md).this[int]

## Declaration

```csharp
public float this[int];
```

### Description

Access the r, g, b,a components using [0], [1], [2], [3] respectively.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Color color = Color.white;
    void Start()
    {
        //The same as color.g = 5
        color[1] = 5;
    }
}
```
