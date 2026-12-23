---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.GetInternalAvatarPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.GetInternalAvatarPose.html"
source_sha256: c98e48b6f8588b1ce71864b8081a474f4ef9e7a5ec1c4661aed890bd76a370ae
---

# [HumanPoseHandler](HumanPoseHandler.md).GetInternalAvatarPose

## Declaration

```csharp
public void GetInternalAvatarPose(NativeArray<float> avatarPose);
```

### Parameters

| Parameter | Description |
| --- | --- |
| avatarPose | The output avatar pose. The avatar pose is expressed as an array of floats. The floats represent the translation and rotation of the joints as local transforms. Each joint local transform is represented by 3 floats for the translation and 4 floats for the rotation (expressed as a quaternion). The joint transform is stored in the array in the same order as the joint paths in the `jointPaths` parameter used to construct the human pose handler. For example, if the human pose handler was constructed with 20 joint paths, the `avatarPose` parameter should be an array of 140 floats. |

### Description

Gets the internal human pose stored in the human pose handler and converts it to an avatar pose.

If the human pose handler was constructed with a skeleton root transform, this method does nothing.
