---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ParentConstraint.RemoveSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ParentConstraint.RemoveSource.html"
source_sha256: 3ac2ca4d71101b06a98991d20f15fcebf9397624705e9be520b51d5d1be3d7e0
---

# [ParentConstraint](Animations.ParentConstraint.md).RemoveSource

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
