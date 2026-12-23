---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.LookAtConstraint.GetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.LookAtConstraint.GetSource.html"
source_sha256: 0b7dd583821a0f72b01101fbf1e5d7878fda071614272dd01ad281c2b60983b0
---

# [LookAtConstraint](Animations.LookAtConstraint.md).GetSource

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
Returns the source object and its weight.

### Description

Gets a constraint source by index.

Throws ArgumentOutOfRangeException, if the index is invalid.
