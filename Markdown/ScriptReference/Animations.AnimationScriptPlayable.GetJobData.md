---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationScriptPlayable.GetJobData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationScriptPlayable.GetJobData.html"
source_sha256: 67fa2c190f99e9a7691c32d3d68bed4f430f65bb21ace0c31e991dddd31105b7
---

# [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md).GetJobData

## Declaration

```csharp
public T GetJobData();
```

### Returns

**T**
Returns the [IAnimationJob](Animations.IAnimationJob.md) data contained in the playable.

### Description

Gets the job data contained in the playable.

The generic type must be the same as the one used for the creation of the playable, otherwise an `ArgumentException` is raised.  
  
Additional resources: the example in [AnimationScriptPlayable.Create](Animations.AnimationScriptPlayable.Create.md).
