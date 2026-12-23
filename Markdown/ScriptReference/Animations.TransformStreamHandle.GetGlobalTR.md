---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.GetGlobalTR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.GetGlobalTR.html"
source_sha256: 68b9f8d707783fb6396a0037b84d9f5500223f73877942cff91e1f6020a372b3
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).GetGlobalTR

## Declaration

```csharp
public void GetGlobalTR(Animations.AnimationStream stream,
out Vector3 position,
out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| position | The position of the transform in world space. |
| rotation | The rotation of the transform in world space. |

### Description

Gets the position and scaled rotation of the transform in world space.
