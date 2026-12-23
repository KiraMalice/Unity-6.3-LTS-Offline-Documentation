---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetIKPositionWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetIKPositionWeight.html"
source_sha256: 1b5b6f708907a9039aebf2ce92b313a35e895dc073aaa549bb79b7637c816c83
---

# [Animator](Animator.md).GetIKPositionWeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public float GetIKPositionWeight(AvatarIKGoal goal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| goal | The AvatarIKGoal that is queried. |

### Description

Gets the translative weight of an IK goal (0 = at the original animation before IK, 1 = at the goal).

An IK goal is a target position and rotation for a specific body part. Unity can calculate how to move the part toward the target from the starting point (ie, the current position and rotation obtained from the animation).  
  
The point calculated by the IK is also influenced by a weight value in the range 0..1 that determines how far between the start and the goal to aim. This function returns the current weight value for the position of the goal.  
  
Additional resources: [GetIKPosition](Animator.GetIKPosition.md), [SetIKPosition](Animator.SetIKPosition.md).
