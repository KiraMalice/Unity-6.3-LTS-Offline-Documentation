---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Color.Equals.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Color.Equals.html"
source_sha256: 80a712bf6fa4051f5160904a8f4ee115d22a12b6da16c15e4ba121ead6a8b03c
---

# [Color](Color.md).Equals

## Declaration

```csharp
public bool Equals(Color other);
```

## Declaration

```csharp
public bool Equals(object other);
```

### Parameters

| Parameter | Description |
| --- | --- |
| other | The other Color that is used for the equality check. |

### Returns

**bool**
True if the given color is exactly equal to this color.

### Description

Returns true if the given color is exactly equal to this color, i.e. if the red, green, blue, and alpha values are exactly the same.

Due to floating point inaccuracies, this might return false for colors which are essentially (but not exactly) equal. Use the == operator to test two Colors for approximate equality.

```csharp
using UnityEngine;

public class ColorEqualsExample : MonoBehaviour
{
    Color a = new Color(1f, 0f, 0f, 1f);
    private Color b = Color.red;
    private Color c = new Color(0f, 1f, 0f, 1f);

    void Start()
    {
        Debug.Assert(a.Equals(b));
        Debug.Assert(!a.Equals(c));
    }
}
```
