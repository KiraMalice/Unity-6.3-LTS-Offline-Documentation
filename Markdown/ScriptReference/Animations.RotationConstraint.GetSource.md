---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.RotationConstraint.GetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.RotationConstraint.GetSource.html"
source_sha256: 97825d16e6e2ae489735d8f69fa062cc4db3d84ac642266bbc1827fb1c5abdab
---

# [RotationConstraint](Animations.RotationConstraint.md).GetSource

## Declaration

```csharp
public Animations.ConstraintSource GetSource(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the source. |

### Returns

**ConstraintSource**
The source object and its weight.

### Description

Gets a constraint source by index.

Throws ArgumentOutOfRangeException, if the index is invalid.
