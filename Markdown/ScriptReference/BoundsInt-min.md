---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundsInt-min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundsInt-min.html"
source_sha256: 104ef531bb5a06100b798bee8b4f73511a6f885352e36b5e9cb2ba881e787d9b
---

# [BoundsInt](BoundsInt.md).min

## Declaration

```csharp
public Vector3Int min;
```

### Description

The minimal point of the box.

This point is contained in the box.

Sets the minimum value of the [BoundsInt](BoundsInt.md). If you enter a minimum value that is greater than the current maximum value, then the entered value becomes the new maximum value and the previous maximum value becomes the new minimum value. The position and size of the [BoundsInt](BoundsInt.md) is then adjusted based on the new minimum and maximum values.
