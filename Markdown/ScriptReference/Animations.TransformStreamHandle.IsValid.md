---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.IsValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.IsValid.html"
source_sha256: 013fb26222acda2642f123623c0818fa071eb777c36f847f8dc7287935a80395
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).IsValid

## Declaration

```csharp
public bool IsValid(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Returns

**bool**
Whether this is a valid handle.

### Description

Returns whether this is a valid handle.

A TransformStreamHandle may be invalid if, for example, you didn't use the correct function to create it. Additional resources: [AnimatorJobExtensions.BindStreamTransform](Animations.AnimatorJobExtensions.BindStreamTransform.md).
