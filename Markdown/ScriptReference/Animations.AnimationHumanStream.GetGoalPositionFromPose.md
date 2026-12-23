---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationHumanStream.GetGoalPositionFromPose.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationHumanStream.GetGoalPositionFromPose.html"
source_sha256: d13ed6a1a5a52319ec55f8e6df294921f61a70eefa8b02e46b37042f3d6f10e0
---

# [AnimationHumanStream](Animations.AnimationHumanStream.md).GetGoalPositionFromPose

## Declaration

```csharp
public Vector3 GetGoalPositionFromPose(AvatarIKGoal index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The AvatarIKGoal that is queried. |

### Returns

**Vector3**
The position of this IK goal.

### Description

Returns the position of this IK goal in world space computed from the stream current pose.
