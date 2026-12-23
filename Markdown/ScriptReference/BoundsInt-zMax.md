---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-zMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-zMax.html"
source_sha256: 5a2bff30863c5bc876c3e7232a3dc885609bf7155c0f367af3cdee697551ee5e
---

# [BoundsInt](BoundsInt.md).zMax

## Declaration

```csharp
public int zMax;
```

### Description

The maximal z point of the box.

Only points with a z component less than this value are contained in the box.

Sets the maximum value of [BoundsInt](BoundsInt.md)'s z point. If you enter a maximum value that is less than the current minimum value, then the entered value becomes the new minimum value and the previous minimum value becomes the new maximum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
