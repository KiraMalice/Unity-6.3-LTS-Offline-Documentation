---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-xMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-xMin.html"
source_sha256: 010964b8cda5ce39bed6cffe6bd271f05ccd881e8c590286b94ab019d1f69504
---

# [BoundsInt](BoundsInt.md).xMin

## Declaration

```csharp
public int xMin;
```

### Description

The minimal x point of the box.

Only points with an x component greater than or equal to this value are contained in the box.

Sets the minimum value of [BoundsInt](BoundsInt.md)'s x point. If you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
