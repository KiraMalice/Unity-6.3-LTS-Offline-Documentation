---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-min.html"
source_sha256: 60d0ae2f7ff68320d42f4d771fcb75065110f500bc907f9c605baf53a335c53d
---

# [RectInt](RectInt.md).min

## Declaration

```csharp
public Vector2Int min;
```

### Description

The lower left corner of the rectangle; which is the minimal position of the rectangle along the x- and y-axes, when it is aligned to both axes.

If you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value. The position and size of the [RectInt](RectInt.md) is then adjusted based on the new minimum and maximum values.
