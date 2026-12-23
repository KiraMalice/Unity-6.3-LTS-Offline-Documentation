---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect-position.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect-position.html"
source_sha256: 190adb5aaf26ccf5c4f225d3881f0c264fcafebf430f3d543f25d41b5733d98c
---

# [Rect](Rect.md).position

## Declaration

```csharp
public Vector2 position;
```

### Description

The X and Y position of the rectangle.

This is the same as [min](Rect-min.md), except that setting it will move the rectangle rather than resize it.

```csharp
using UnityEngine;

// Show Rect, the position selected randomly.

public class RectExample : MonoBehaviour
{
    private Rect rect;

    void Start()
    {
        rect = new Rect(600 * Random.value, 450 * Random.value, 200, 150);
    }

    void Update()
    {
        if (Input.GetKeyDown("space"))
        {
            rect.position = new Vector2(600 * Random.value, 450 * Random.value);
        }
    }

    // display a rectangle
    void OnGUI()
    {
        GUI.Box(rect, "");
    }
}
```
