---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AimConstraint.SetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AimConstraint.SetSource.html"
source_sha256: e324227f1e100afaa2f73162cb1220fd17c557901943b972090ce1a14191e984
---

# [AimConstraint](Animations.AimConstraint.md).SetSource

## Declaration

```csharp
public void SetSource(int index,
Animations.ConstraintSource source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the source to set. |
| source | The source object and its weight. |

### Description

Sets a source at a specified index.

Throws ArgumentOutOfRangeException, if the index is invalid.
