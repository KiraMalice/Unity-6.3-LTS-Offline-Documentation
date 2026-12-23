---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-zMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-zMin.html"
source_sha256: 55681b03597b0a19e6e9d5a6655f01d64c06a43b5dfeed64c370e38344bf4133
---

# [BoundsInt](BoundsInt.md).zMin

## Declaration

```csharp
public int zMin;
```

### Description

The minimal z point of the box.

Only points with a z component greater than or equal to this value are contained in the box.

Sets the minimum value of [BoundsInt](BoundsInt.md)'s z point. If you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
