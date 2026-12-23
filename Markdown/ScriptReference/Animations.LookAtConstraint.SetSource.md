---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.LookAtConstraint.SetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.LookAtConstraint.SetSource.html"
source_sha256: 032f71320a6a8d59aa45ce7c2b1916c98b5b5f4f0b1b2959c418702bb85d1d4c
---

# [LookAtConstraint](Animations.LookAtConstraint.md).SetSource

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
