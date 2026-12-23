---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPoseHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPoseHandler.html"
source_sha256: 3a9e3db307c3bd90d791540324ef166ccf856414f2ee72101b292ddc17e16371
---

# HumanPoseHandler

class in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Use this class to create, read, and write the [HumanPose](HumanPose.md) for a humanoid avatar skeleton hierarchy or an avatar pose.

### Constructors

| Constructor | Description |
| --- | --- |
| [HumanPoseHandler](HumanPoseHandler-ctor.md) | Creates a human pose handler from an avatar and a root transform and either a list of joint paths. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetHumanPose](HumanPoseHandler.GetHumanPose.md) | Computes a human pose from the avatar skeleton, stores the pose in the human pose handler, and returns the human pose. |
| [GetInternalAvatarPose](HumanPoseHandler.GetInternalAvatarPose.md) | Gets the internal human pose stored in the human pose handler and converts it to an avatar pose. |
| [GetInternalHumanPose](HumanPoseHandler.GetInternalHumanPose.md) | Gets the internal human pose stored in the human pose handler. |
| [SetHumanPose](HumanPoseHandler.SetHumanPose.md) | Stores the specified human pose inside the human pose handler. |
| [SetInternalAvatarPose](HumanPoseHandler.SetInternalAvatarPose.md) | Converts an avatar pose to a human pose and stores it as the internal human pose inside the human pose handler. |
| [SetInternalHumanPose](HumanPoseHandler.SetInternalHumanPose.md) | Stores the specified human pose as the internal human pose inside the human pose handler. |
