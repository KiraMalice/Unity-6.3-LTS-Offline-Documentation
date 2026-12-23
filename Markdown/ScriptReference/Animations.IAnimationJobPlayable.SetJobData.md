---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.IAnimationJobPlayable.SetJobData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.IAnimationJobPlayable.SetJobData.html"
source_sha256: a402daf029ec8758a1613c2445cad9d500e462dec567253bcd08f598f756b9dc
---

# [IAnimationJobPlayable](Animations.IAnimationJobPlayable.md).SetJobData

## Declaration

```csharp
public void SetJobData(T jobData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| jobData | The new [IAnimationJob](Animations.IAnimationJob.md) data to set in the playable. |

### Description

Sets a new job data in the playable.

The generic type must be the same as the one used for the creation of the playable.
