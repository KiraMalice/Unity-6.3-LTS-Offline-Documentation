---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.GetHumanPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.GetHumanPose.html"
source_sha256: 7f5c8d73e3860863a5fa534242eb5b169a4ffbb6581a465ad34bc6e311b5bdc4
---

# [HumanPoseHandler](HumanPoseHandler.md).GetHumanPose

## Declaration

```csharp
public void GetHumanPose(ref HumanPose humanPose);
```

### Parameters

| Parameter | Description |
| --- | --- |
| humanPose | The output human pose. In the human pose, the `bodyPosition` and `bodyRotation` are the position and rotation of the approximate center of mass of the humanoid in world space. `bodyPosition` is normalized: the position is divided by `avatar` human scale. |

### Description

Computes a human pose from the avatar skeleton, stores the pose in the human pose handler, and returns the human pose.

If the human pose handler was constructed with `jointPaths`, it is not bound to a skeleton transform hierarchy. In this case, `GetHumanPose` returns the internally stored human pose as the output.
