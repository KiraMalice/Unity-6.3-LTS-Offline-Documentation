---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformSceneHandle.GetLocalTRS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformSceneHandle.GetLocalTRS.html"
source_sha256: 019cf00196f78b1401a78dcf17b72968ceb4c0e0bfef5fd92eeead4147b85739
---

# [TransformSceneHandle](Animations.TransformSceneHandle.md).GetLocalTRS

## Declaration

```csharp
public void GetLocalTRS(Animations.AnimationStream stream,
out Vector3 position,
out Quaternion rotation,
out Vector3 scale);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The AnimationStream that manages this handle. |
| position | The position of the transform relative to the parent. |
| rotation | The rotation of the transform relative to the parent. |
| scale | The scale of the transform relative to the parent. |

### Description

Gets the position, rotation and scale of the transform relative to the parent.
