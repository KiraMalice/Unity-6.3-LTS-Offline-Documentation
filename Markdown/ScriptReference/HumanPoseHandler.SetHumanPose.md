---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.SetHumanPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.SetHumanPose.html"
source_sha256: 935600f4ae6e044df8ab4c0da9b17504d92adb09e4d27715ddce23e52d6c17f5
---

# [HumanPoseHandler](HumanPoseHandler.md).SetHumanPose

## Declaration

```csharp
public void SetHumanPose(ref HumanPose humanPose);
```

### Parameters

| Parameter | Description |
| --- | --- |
| humanPose | The human pose to set. In the human pose, the `bodyPosition` and `bodyRotation` are the position and rotation of the approximate center of mass of the humanoid. This is relative to the humanoid root transform and it is normalized: the local position is divided by `avatar` human scale. |

### Description

Stores the specified human pose inside the human pose handler.

If the `HumanPoseHander` was constructed from an `avatar` and a `root`, the human pose is applied to the transform hierarchy representing the humanoid in the scene. If the `HumanPoseHander` was constructed from an `avatar` and `jointPaths`, the human pose is not bound to a transform hierarchy.
