---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationScriptPlayable.SetProcessInputs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationScriptPlayable.SetProcessInputs.html"
source_sha256: b1dd55e65e8bc4e34bde683820f3d0ebee1c9bcd878975303b8fe1a04a029409
---

# [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md).SetProcessInputs

## Declaration

```csharp
public void SetProcessInputs(bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The new value for processing the inputs or not. |

### Description

Sets the new value for processing the inputs or not.

In some cases, like for custom mixers, it is wanted to have full control over which inputs are processed or not. This method allows to set that: when set to `true` (the default value), all the inputs are processed before processing the current [AnimationScriptPlayable](Animations.AnimationScriptPlayable.md); when set to `false`, the playable inputs aren't processed and the user can force to process specific inputs using [AnimationStream.GetInputStream](Animations.AnimationStream.GetInputStream.md) on the `stream` provided with the methods in [IAnimationJob](Animations.IAnimationJob.md).  
  
Additional resources: [AnimationStream](Animations.AnimationStream.md).
