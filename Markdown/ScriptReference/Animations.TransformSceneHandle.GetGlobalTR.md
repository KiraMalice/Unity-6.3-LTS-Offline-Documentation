---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformSceneHandle.GetGlobalTR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformSceneHandle.GetGlobalTR.html"
source_sha256: 0d6b66c61851cf9c28d276921452f6d694036a160ab4b4d9a73533ac750af87f
---

# [TransformSceneHandle](Animations.TransformSceneHandle.md).GetGlobalTR

## Declaration

```csharp
public void GetGlobalTR(Animations.AnimationStream stream,
out Vector3 position,
out Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The AnimationStream that manages this handle. |
| position | The position of the transform in world space. |
| rotation | The rotation of the transform in world space. |

### Description

Gets the position and scaled rotation of the transform in world space.
