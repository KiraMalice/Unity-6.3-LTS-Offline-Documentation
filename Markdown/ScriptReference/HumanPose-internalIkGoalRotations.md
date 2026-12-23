---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HumanPose-internalIkGoalRotations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HumanPose-internalIkGoalRotations.html"
source_sha256: 485556a11eba5fdb1c1ee49096f7d1edacf95dc6033582cde410c54a75343334
---

# [HumanPose](HumanPose.md).internalIkGoalRotations

## Declaration

```csharp
public ReadOnlySpan<Quaternion> internalIkGoalRotations;
```

### Description

The rotations of the four IK goals: left foot, right foot, left hand and right hand, as used internally in the Humanoid system.

These values can be used to create Avatar IK goal rotation keyframes in Humanoid AnimationClips.  
  
**Note**: [HumanPose.internalIkGoalRotations](HumanPose-internalIkGoalRotations.md) cannot be used directly to calculate global rotations, as they are offset to follow internal Humanoid logic. To calculate global IK goal rotations, see [HumanPose.ikGoalRotations](HumanPose-ikGoalRotations.md).
