---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AimConstraint.RemoveSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AimConstraint.RemoveSource.html"
source_sha256: 44e0cdc2e7fca141866c91379bfb5c907bcc63da6c53e758f21727ba214b11b0
---

# [AimConstraint](Animations.AimConstraint.md).RemoveSource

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
