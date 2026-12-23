---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformSceneHandle.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformSceneHandle.IsValid.html"
source_sha256: 3c6e3bb803e972b6d567eb15165a154aec8552f5041c7d7b200903873529e873
---

# [TransformSceneHandle](Animations.TransformSceneHandle.md).IsValid

## Declaration

```csharp
public bool IsValid(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The AnimationStream that manages this handle. |

### Returns

**bool**
Whether this is a valid handle.

### Description

Returns whether this is a valid handle.

A TransformSceneHandle may be invalid if, for example, the transform binded to this handle is deleted or if you didn't use the correct function to create it.  
  
Additional resources: [AnimatorJobExtensions.BindSceneTransform](Animations.AnimatorJobExtensions.BindSceneTransform.md).
