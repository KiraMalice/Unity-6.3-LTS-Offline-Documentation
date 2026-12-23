---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.GetLocalTRS.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.GetLocalTRS.html"
source_sha256: 3295f9ea438b7f8f14f15349a6c216d2691ff4fe92e20d5988fe7c1d77b611ad
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).GetLocalTRS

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
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| position | The position of the transform relative to the parent. |
| rotation | The rotation of the transform relative to the parent. |
| scale | The scale of the transform relative to the parent. |

### Description

Gets the position, rotation and scale of the transform relative to the parent.
