---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.SetLocalTRS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.SetLocalTRS.html"
source_sha256: 54a9b22dcafc5ed04a07814214fa43462dbf6b31f8ef2345bf429487b0d5b3bb
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).SetLocalTRS

## Declaration

```csharp
public void SetLocalTRS(Animations.AnimationStream stream,
Vector3 position,
Quaternion rotation,
Vector3 scale,
bool useMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| position | The position of the transform relative to the parent. |
| rotation | The rotation of the transform relative to the parent. |
| scale | The scale of the transform relative to the parent. |
| useMask | Set to true to write the specified parameters if the matching stream parameters have not already been modified. |

### Description

Sets the position, rotation and scale of the transform relative to the parent.
