---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.ScaleConstraint.RemoveSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.ScaleConstraint.RemoveSource.html"
source_sha256: 1cc2e86dafe7cdc552a5bc025b490e78da937c3ab99749c67ff3ce4c2ddc69ae
---

# [ScaleConstraint](Animations.ScaleConstraint.md).RemoveSource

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
