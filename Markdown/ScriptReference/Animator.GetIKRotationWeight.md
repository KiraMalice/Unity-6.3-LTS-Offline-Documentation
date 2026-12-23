---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetIKRotationWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetIKRotationWeight.html"
source_sha256: 20baf2cc3287c15870ce991d92149251609b12963127cdaa1895adef59fc8184
---

# [Animator](Animator.md).GetIKRotationWeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float GetIKRotationWeight(AvatarIKGoal goal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| goal | The AvatarIKGoal that is queried. |

### Description

Gets the rotational weight of an IK goal (0 = rotation before IK, 1 = rotation at the IK goal).

An IK goal is a target position and rotation for a specific body part. Unity can calculate how to move the part toward the target from the starting point (ie, the current position and rotation obtained from the animation).  
  
The rotation calculated by the IK is also influenced by a weight value in the range 0..1 that determines how far between the start and the goal to aim. This function returns the current weight value for the rotation of the goal.  
  
Additional resources: [GetIKRotation](Animator.GetIKRotation.md), [SetIKRotation](Animator.SetIKRotation.md).
