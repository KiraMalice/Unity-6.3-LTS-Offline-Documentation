---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetIKPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetIKPosition.html"
source_sha256: e2ed5ea7ae74a8389d7bb4a786f1ec49c4a5a43b7f8096297702f68c71c51c98
---

# [Animator](Animator.md).GetIKPosition

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public Vector3 GetIKPosition(AvatarIKGoal goal);
```

### Parameters

| Parameter | Description |
| --- | --- |
| goal | The AvatarIKGoal that is queried. |

### Returns

**Vector3**
Return the current position of this IK goal in world space.

### Description

Gets the position of an IK goal.

An IK goal is a target position and rotation for a specific body part. Unity can calculate how to move the part toward the target from the starting point (ie, the current position and rotation obtained from the animation).  
  
This function gets the current position of the specified goal in world space.  
  
Additional resources: [GetIKPositionWeight](Animator.GetIKPositionWeight.md), [SetIKPosition](Animator.SetIKPosition.md).
