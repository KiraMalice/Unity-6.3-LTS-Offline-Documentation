---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IConstraint.RemoveSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IConstraint.RemoveSource.html"
source_sha256: d4fd4e5c45b47c288554e2fc286f32f0228c99d0c63cf05a8337c5972715229a
---

# [IConstraint](Animations.IConstraint.md).RemoveSource

## Declaration

```csharp
public void RemoveSource(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the source to remove. |

### Description

Removes a source from the component.

Throws InvalidOperationException, if the list of sources is empty. Throws ArgumentOutOfRangeException, if the index is invalid.
