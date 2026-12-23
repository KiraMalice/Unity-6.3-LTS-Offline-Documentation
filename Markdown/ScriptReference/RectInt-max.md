---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectInt-max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectInt-max.html"
source_sha256: b787ed9dfb0dfe155bd73fe505a889d3a628194a05cc6aa4fd72e6f6163812d8
---

# [RectInt](RectInt.md).max

## Declaration

```csharp
public Vector2Int max;
```

### Description

The upper right corner of the rectangle; which is the maximal position of the rectangle along the x- and y-axes, when it is aligned to both axes.

If you enter a maximum value that is less than the current minimum value, then the entered value becomes the new minimum value and the previous minimum value becomes the new maximum value. The position and size of the [RectInt](RectInt.md) is then adjusted based on the new minimum and maximum values.
