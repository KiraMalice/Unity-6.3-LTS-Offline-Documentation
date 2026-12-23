---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.SetGlobalTR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.SetGlobalTR.html"
source_sha256: b525df9c1bef7d2ea8eaeb6f73cec270ada49afcc4f8c1ac9739028624bff9ae
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).SetGlobalTR

## Declaration

```csharp
public void SetGlobalTR(Animations.AnimationStream stream,
Vector3 position,
Quaternion rotation,
bool useMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |
| position | The position of the transform in world space. |
| rotation | The rotation of the transform in world space. |
| useMask | Set to true to write the specified parameters if the matching stream parameters have not already been modified. |

### Description

Sets the position and rotation of the transform in world space.
