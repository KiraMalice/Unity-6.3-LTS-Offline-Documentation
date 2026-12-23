---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.SetInternalHumanPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.SetInternalHumanPose.html"
source_sha256: a6a3d4b0a2b9329565351f8f807725ffef7432a25f46fca04941c6e26a433dbd
---

# [HumanPoseHandler](HumanPoseHandler.md).SetInternalHumanPose

## Declaration

```csharp
public void SetInternalHumanPose(ref HumanPose humanPose);
```

### Parameters

| Parameter | Description |
| --- | --- |
| humanPose | The human pose to set. In the human pose, the `bodyPosition` and `bodyRotation` are the position and rotation of the approximate center of mass of the humanoid. This is relative to the humanoid root transform and it is normalized: the local position is divided by `avatar` human scale. |

### Description

Stores the specified human pose as the internal human pose inside the human pose handler.

If the human pose handler is not bound to a transform hierarchy representing a humanoid in the scene, the humanoids's root transform is considered to be the identity transform.
