---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetIKRotationWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetIKRotationWeight.html"
source_sha256: b2789ad714b98283d8fed864ae5658611ee04f889ee98707cb6f8b944eb2917d
---

# [Animator](Animator.md).SetIKRotationWeight

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetIKRotationWeight(AvatarIKGoal goal,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| goal | The AvatarIKGoal that is set. |
| value | The rotational weight. |

### Description

Sets the rotational weight of an IK goal (0 = rotation before IK, 1 = rotation at the IK goal).

An IK goal is a target position and rotation for a specific body part. Unity can calculate how to move the part toward the target from the starting point (ie, the current position and rotation obtained from the animation).  
  
This function sets a weight value in the range 0..1 to determine how far between the start and goal rotations the IK will aim. The goal itself is set separately using [SetIKRotation](Animator.SetIKRotation.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Transform objToAimAt;
    Animator animator;

    void Start()
    {
        animator = GetComponent<Animator>();
    }

    void OnAnimatorIK(int layerIndex)
    {
        Quaternion handRotation = Quaternion.LookRotation(objToAimAt.position - transform.position);
        animator.SetIKRotationWeight(AvatarIKGoal.RightHand, 1.0f);
        animator.SetIKRotation(AvatarIKGoal.RightHand, handRotation);
    }
}
```

Additional resources: [SetIKRotation](Animator.SetIKRotation.md), [SetIKPositionWeight](Animator.SetIKPositionWeight.md).
