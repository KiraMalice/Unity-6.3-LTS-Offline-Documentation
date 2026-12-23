---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-yMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-yMax.html"
source_sha256: 46431fc194aea785c7aa05061734a92aeaa0fa39ab1fadbcdafc26e43c3d8d9c
---

# [BoundsInt](BoundsInt.md).yMax

## Declaration

```csharp
public int yMax;
```

### Description

The maximal y point of the box.

Only points with a y component less than this value are contained in the box.

Sets the maximum value of [BoundsInt](BoundsInt.md)'s y point. If you enter a maximum value that is less than the current minimum value, then the entered value becomes the new minimum value and the previous minimum value becomes the new maximum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
