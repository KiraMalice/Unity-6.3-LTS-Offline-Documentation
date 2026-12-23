---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour.OnAnimatorIK.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour.OnAnimatorIK.html"
source_sha256: f7fd2ac74304367b065d1e99dd6a2d89addedbe316423c78815c931dc6e34b6f
---

# [MonoBehaviour](MonoBehaviour.md).OnAnimatorIK(int)

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| layerIndex | The index of the layer on which the IK solver is called. |

### Description

Callback for setting up animation IK (inverse kinematics).

`OnAnimatorIK` is called by the [Animator](Animator.md) component immediately before it updates its internal IK system. This callback can be used to set the positions of the IK goals and their respective weights.  
  
`OnAnimatorIK` is only called if the following requirements are met:

- The Animator component must reference an [Avatar](Avatar.md) configured as Humanoid. Generic or Legacy avatars do not support IK.
- The Animator Controller layer you want to process IK on must have the IK Pass option enabled.
- The Animator component must be enabled and playing an animation on the GameObject.
- The script containing `OnAnimatorIK` must be attached to the GameObject with the Animator component.

Common uses include:

- Setting the position and rotation of IK goals, such as hands and feet, to interact with objects or reach targets in the environment.
- Blending between animation-driven and IK-driven motion by adjusting IK weights.
- Creating procedural animations, such as looking at a target or reaching for an object.

Additional resources: [AnimatorController](Animations.AnimatorController.md), [Avatar](Avatar.md), [Animator](Animator.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    float leftFootPositionWeight;
    float leftFootRotationWeight;
    Transform leftFootObj;

    private Animator animator;

    void Start()
    {
        animator = GetComponent<Animator>();
    }

    void OnAnimatorIK(int layerIndex)
    {
        animator.SetIKPositionWeight(AvatarIKGoal.LeftFoot, leftFootPositionWeight);
        animator.SetIKRotationWeight(AvatarIKGoal.LeftFoot, leftFootRotationWeight);
        animator.SetIKPosition(AvatarIKGoal.LeftFoot, leftFootObj.position);
        animator.SetIKRotation(AvatarIKGoal.LeftFoot, leftFootObj.rotation);
    }
}
```

Additional resources: [Animator.SetIKPosition](Animator.SetIKPosition.md), [Animator.SetIKPositionWeight](Animator.SetIKPositionWeight.md), [Animator.SetIKRotation](Animator.SetIKRotation.md), [Animator.SetIKRotationWeight](Animator.SetIKRotationWeight.md).
