---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.GetSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.GetSource.html"
source_sha256: fcfe311574d34d921118d342500fc86555ea624cc690a7df3d95ff7cc8a5c718
---

# [ParentConstraint](Animations.ParentConstraint.md).GetSource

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

Throws InvalidOperationException, if the list of sources is empty. Throws ArgumentOutOfRangeException, if the index is invalid.
