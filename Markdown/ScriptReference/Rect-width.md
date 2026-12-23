---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-width.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-width.html"
source_sha256: 9c5667ffd2ebc51b293a0d67d30ce848aa2d3445abaad329e1262ad21ee15215
---

# [Rect](Rect.md).width

## Declaration

```csharp
public float width;
```

### Description

The width of the rectangle, measured from the X position.

Setting this value will also change [xMax](Rect-xMax.md).

```csharp
using UnityEngine;

public class RectExample : MonoBehaviour
{
    // Use this for initialization
    void Start()
    {
        Rect rect = new Rect(10, 10, 50, 30);
        Debug.Log("width = " + rect.width); // prints: width = 50
        rect.width = 20;
        Debug.Log("new max x = " + rect.xMax); // prints: new max x = 30
    }
}
```
