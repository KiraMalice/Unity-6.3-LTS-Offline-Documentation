---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.SetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.SetSource.html"
source_sha256: cc0c2d9724e584c412e86a8130f4ad791766bffd30350cdf878b0b4e5d99945f
---

# [ParentConstraint](Animations.ParentConstraint.md).SetSource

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
