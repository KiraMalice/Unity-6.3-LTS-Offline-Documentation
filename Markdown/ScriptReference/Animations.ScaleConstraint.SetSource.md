---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ScaleConstraint.SetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ScaleConstraint.SetSource.html"
source_sha256: df206911d298ee4066041c35f613209890fe2a94967691b20dcbd7753b963fe9
---

# [ScaleConstraint](Animations.ScaleConstraint.md).SetSource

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
