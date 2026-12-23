---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-height.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-height.html"
source_sha256: 3e7031e114d99055c7ed7df31f3c56d0a9bf4874b78bf7aeef60298838f6a086
---

# [Rect](Rect.md).height

## Declaration

```csharp
public float height;
```

### Description

The height of the rectangle, measured from the Y position.

Setting this value will also change [yMax](Rect-yMax.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        Rect rect = new Rect(0, 0, 10, 10);
        print(rect.height);
        rect.height = 20;
    }
}
```
