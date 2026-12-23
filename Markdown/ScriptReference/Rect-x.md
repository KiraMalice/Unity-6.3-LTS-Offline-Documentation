---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-x.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-x.html"
source_sha256: 589fe7d7819c592df5f642babaf9ef089cf14a1deb64075ae1fdac9a7b4af956
---

# [Rect](Rect.md).x

## Declaration

```csharp
public float x;
```

### Description

The X coordinate of the rectangle.

This value is the same as [xMin](Rect-xMin.md), but setting it will move the rectangle rather than resize it.

```csharp
using UnityEngine;

public class RectExample : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
        Rect rect = new Rect(10, 10, 50, 30);
        Debug.Log("x = " + rect.x); // -- prints: x = 10
        rect.x = 20;
        Debug.Log(rect); // prints: (x:20, y:10, width:50, height:30)
    }
}
```
