---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetIKPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetIKPosition.html"
source_sha256: 30c6077dae3809217aaa3124ada3c962fabd5eea6d50897129024396f5be46b7
---

# [Animator](Animator.md).SetIKPosition

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetIKPosition(AvatarIKGoal goal,
Vector3 goalPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| goal | The AvatarIKGoal that is set. |
| goalPosition | The position in world space. |

### Description

Sets the position of an IK goal.

An IK goal is a target position and rotation for a specific body part. Unity can calculate how to move the part toward the target from the starting point (ie, the current position and rotation obtained from the animation).  
  
This function sets the position of the ultimate goal in world space; the actual point in space where the body part ends up is also influenced by a weight parameter that specifies how far between the start and the goal the IK should aim (a value in the range 0..1).  
  
This function should always be called in [MonoBehaviour.OnAnimatorIK](MonoBehaviour.OnAnimatorIK.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Transform objToPickUp;
    Animator animator;

    void Start()
    {
        animator = GetComponent<Animator>();
    }

    void OnAnimatorIK(int layerIndex)
    {
        float reach = animator.GetFloat("RightHandReach");
        animator.SetIKPositionWeight(AvatarIKGoal.RightHand, reach);
        animator.SetIKPosition(AvatarIKGoal.RightHand, objToPickUp.position);
    }
}
```

Additional resources: [SetIKPositionWeight](Animator.SetIKPositionWeight.md), [SetIKRotation](Animator.SetIKRotation.md).
