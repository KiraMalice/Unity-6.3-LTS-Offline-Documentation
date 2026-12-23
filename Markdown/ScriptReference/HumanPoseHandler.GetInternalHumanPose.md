---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.GetInternalHumanPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.GetInternalHumanPose.html"
source_sha256: 677bbc63e8764f67b7407a135f212082e69e36c5931c65e81c7237a7df93879f
---

# [HumanPoseHandler](HumanPoseHandler.md).GetInternalHumanPose

## Declaration

```csharp
public void GetInternalHumanPose(ref HumanPose humanPose);
```

### Parameters

| Parameter | Description |
| --- | --- |
| humanPose | The output human pose. In the human pose, the `bodyPosition` and `bodyRotation` are the position and rotation of the approximate center of mass of the humanoid in world space. `bodyPosition` is normalized: the position is divided by `avatar` human scale. |

### Description

Gets the internal human pose stored in the human pose handler.
