---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IConstraint.SetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IConstraint.SetSource.html"
source_sha256: 7bfa6454e7d80050f7e353d3cfa15f1b0e3ef50a2313b89f40374171d6bb8e30
---

# [IConstraint](Animations.IConstraint.md).SetSource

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
