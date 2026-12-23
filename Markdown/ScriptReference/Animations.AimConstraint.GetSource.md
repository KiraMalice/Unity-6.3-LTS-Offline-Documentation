---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AimConstraint.GetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AimConstraint.GetSource.html"
source_sha256: 2e2f565c4177762bc37e20683cca99f6f20f939c250ea0ff262cfee3e36b9d8f
---

# [AimConstraint](Animations.AimConstraint.md).GetSource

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
