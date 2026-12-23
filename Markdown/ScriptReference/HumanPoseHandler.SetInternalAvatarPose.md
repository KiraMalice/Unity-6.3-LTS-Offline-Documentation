---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.SetInternalAvatarPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.SetInternalAvatarPose.html"
source_sha256: a796f7de3db315e8a169188c31f4e2c17e4a20c6ad8a3ae3a50fa4cadad00278
---

# [HumanPoseHandler](HumanPoseHandler.md).SetInternalAvatarPose

## Declaration

```csharp
public void SetInternalAvatarPose(NativeArray<float> avatarPose);
```

### Parameters

| Parameter | Description |
| --- | --- |
| avatarPose | The input avatar pose. The avatar pose is expressed as an array of floats. The floats represent the translation and rotation of the joints as local transforms. Each joint local transform is represented by 3 floats for the translation and 4 floats for the rotation (expressed as a quaternion). The joint transform is stored in the array in the same order as the joint paths in the `jointPaths` parameter used to construct the human pose handler. For example, if the human pose handler was constructed with 20 joint paths, the `avatarPose` parameter should be an array of 140 floats. |

### Description

Converts an avatar pose to a human pose and stores it as the internal human pose inside the human pose handler.

If the human pose handler was constructed with a skeleton root transform, this method does nothing.
