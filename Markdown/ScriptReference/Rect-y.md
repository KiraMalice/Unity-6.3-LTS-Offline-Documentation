---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-y.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-y.html"
source_sha256: 879009b468ea54e3845e6b5e04c80a77fef04655d44d42e794dec62b66925e3a
---

# [Rect](Rect.md).y

## Declaration

```csharp
public float y;
```

### Description

The Y coordinate of the rectangle.

This value is the same as [yMin](Rect-yMin.md), but setting it will move the
rectangle rather than resize it.

```csharp
using UnityEngine;

public class RectExample : MonoBehaviour
{
    void Start()
    {
        Rect rect = new Rect(10, 10, 50, 30);
        // prints: y = 10
        Debug.Log("y = " + rect.y);

        rect.y = 20;
        // prints: (x:10, y:20, width:50, height:30)
        Debug.Log(rect);
    }
}
```
