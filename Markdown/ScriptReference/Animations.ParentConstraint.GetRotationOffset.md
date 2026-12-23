---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.GetRotationOffset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.GetRotationOffset.html"
source_sha256: 701292e4b8dc468725458c1eb730970f0667103c82618dd617b5cde23f06fece
---

# [ParentConstraint](Animations.ParentConstraint.md).GetRotationOffset

## Declaration

```csharp
public Vector3 GetRotationOffset(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the constraint source. |

### Returns

**Vector3**
The rotation offset, as Euler angles.

### Description

Gets the rotation offset associated with a source by index.

Throws InvalidOperationException, if the list of sources is empty. Throws ArgumentOutOfRangeException, if the index is invalid.
