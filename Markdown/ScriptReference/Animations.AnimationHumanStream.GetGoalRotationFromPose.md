---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.GetGoalRotationFromPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.GetGoalRotationFromPose.html"
source_sha256: 79e36f7aafac84726e3508ad1157bb99f233d847cacb7be6827a4741325e5d30
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).GetGoalRotationFromPose

## Declaration

```csharp
public Quaternion GetGoalRotationFromPose(AvatarIKGoal index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The AvatarIKGoal that is queried. |

### Returns

**Quaternion**
The rotation of this IK goal.

### Description

Returns the rotation of this IK goal in world space computed from the stream current pose.
