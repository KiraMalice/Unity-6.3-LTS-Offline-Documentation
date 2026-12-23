---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IConstraint.GetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IConstraint.GetSource.html"
source_sha256: 6cbca0c6b622311290d4a79b6b461355af62c3c22fc28bc24e6fba5673643b29
---

# [IConstraint](Animations.IConstraint.md).GetSource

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
