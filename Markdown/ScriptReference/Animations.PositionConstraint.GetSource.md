---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PositionConstraint.GetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PositionConstraint.GetSource.html"
source_sha256: 79b17d2b974b5981b669f5e2727c0bcc405d26407f571239e6b458938bd02420
---

# [PositionConstraint](Animations.PositionConstraint.md).GetSource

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
