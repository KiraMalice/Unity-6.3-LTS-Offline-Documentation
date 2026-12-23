---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-max.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-max.html"
source_sha256: 8ed8bf21f35959fb7f59996f810fbc687f85a4e2ef99a69d8396155b102cbb30
---

# [BoundsInt](BoundsInt.md).max

## Declaration

```csharp
public Vector3Int max;
```

### Description

The maximal point of the box.

This point is not contained in the box.

Sets the maximum value of the [BoundsInt](BoundsInt.md). If you enter a maximum value that is less than the current minimum value, then the entered value becomes the new minimum value and the previous minimum value becomes the new maximum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
