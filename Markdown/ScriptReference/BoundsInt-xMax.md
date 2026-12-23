---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-xMax.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-xMax.html"
source_sha256: ae4f87b454d0ed6fab6f9213c14281d6c63f914b98e70d0f4a399b70f6b0a73d
---

# [BoundsInt](BoundsInt.md).xMax

## Declaration

```csharp
public int xMax;
```

### Description

The maximal x point of the box.

Only points with an x component less than this value are contained in the box.

Sets the maximum value of [BoundsInt](BoundsInt.md)'s x point. If you enter a maximum value that is less than the current minimum value, then the entered value becomes the new minimum value and the previous minimum value becomes the new maximum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
