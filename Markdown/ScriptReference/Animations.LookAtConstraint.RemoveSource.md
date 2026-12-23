---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.LookAtConstraint.RemoveSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.LookAtConstraint.RemoveSource.html"
source_sha256: 3b1ab460a1012896fa725cd39da2105cc4aa37d833d3e12191387368790a1d3c
---

# [LookAtConstraint](Animations.LookAtConstraint.md).RemoveSource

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
