---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationScriptPlayable.SetJobData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationScriptPlayable.SetJobData.html"
source_sha256: 4d92575ea867d1e02969bb152d128c851f3419d4e001188e9610e69e27515079
---

# [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md).SetJobData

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

The generic type must be the same as the one used for the creation of the playable, otherwise an `ArgumentException` is raised.  
  
Additional resources: [AnimationScriptPlayable.Create](Animations.AnimationScriptPlayable.Create.md).
