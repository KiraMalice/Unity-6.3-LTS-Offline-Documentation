---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rect.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rect.Contains.html"
source_sha256: d8cd46febec596eb06cecc10cb0d94fcd5e839f5abac41d7f7c5c158d2ed7d2f
---

# [Rect](Rect.md).Contains

## Declaration

```csharp
public bool Contains(Vector2 point);
```

## Declaration

```csharp
public bool Contains(Vector3 point);
```

## Declaration

```csharp
public bool Contains(Vector3 point,
bool allowInverse);
```

### Parameters

| Parameter | Description |
| --- | --- |
| point | Point to test. |
| allowInverse | Does the test allow the Rect's width and height to be negative? |

### Returns

**bool**
True if the point lies within the specified rectangle.

### Description

Returns true if the `x` and `y` components of `point` is a point inside this rectangle. If `allowInverse` is present and true, the width and height of the Rect are allowed to take negative values (ie, the min value is greater than the max), and the test will still work.

```csharp
using UnityEngine;

public class RectExample : MonoBehaviour
{
    void Update()
    {
        Rect rect = new Rect(0, 0, 150, 150);
        if (rect.Contains(Input.mousePosition))
            Debug.Log("Inside");
    }
}
```
