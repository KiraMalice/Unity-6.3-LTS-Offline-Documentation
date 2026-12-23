---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-yMin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-yMin.html"
source_sha256: 00535b0a69eceb52b9029ac956e8ac5130fccc4002ce2988cb0de3da22f1a8d2
---

# [BoundsInt](BoundsInt.md).yMin

## Declaration

```csharp
public int yMin;
```

### Description

The minimal y point of the box.

Only points with a y component greater than or equal to this value are contained in the box.

Sets the minimum value of [BoundsInt](BoundsInt.md)'s y point. If you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
