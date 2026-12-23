---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-center.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-center.html"
source_sha256: 4d733531aaa5e249d5dd2f09fb2df219107d0cab5763f7baa64cb073f94d3eb3
---

# [Rect](Rect.md).center

## Declaration

```csharp
public Vector2 center;
```

### Description

The position of the center of the rectangle.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Rect rect = new Rect(0, 0, 100, 100);
        print(rect.center);
        rect.center = new Vector2(50, 50);
    }
}
```
