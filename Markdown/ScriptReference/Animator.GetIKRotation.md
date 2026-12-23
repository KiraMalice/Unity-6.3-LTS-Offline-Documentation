---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetIKRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetIKRotation.html"
source_sha256: 7eba3908953a8841f90bdc963d4587194edc1ecf3ee2eca55802dd126e7ae789
---

# [Animator](Animator.md).GetIKRotation

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Quaternion GetIKRotation(AvatarIKGoal goal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| goal | The AvatarIKGoal that is is queried. |

### Description

Gets the rotation of an IK goal.

An IK goal is a target position and rotation for a specific body part. Unity can calculate how to move the part toward the target from the starting point (ie, the current position and rotation obtained from the animation).  
  
This function gets the current rotation of the specified goal in world space.  
  
Additional resources: [GetIKRotationWeight](Animator.GetIKRotationWeight.md), [SetIKRotation](Animator.SetIKRotation.md).
