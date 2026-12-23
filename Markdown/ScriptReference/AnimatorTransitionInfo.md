---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorTransitionInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorTransitionInfo.html"
source_sha256: 4c3a09cca5767df28c4fd743554f660696de65f23d5b6539c9127101c86f8723
---

# AnimatorTransitionInfo

struct in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Information about the current transition on a specific state machine layer.

Use [Animator.GetAnimatorTransitionInfo](Animator.GetAnimatorTransitionInfo.md) to access transition information during playmode. Use this information to, for example, check the current transition and measure its progress. You can use the weight of the target state to measure the progress of a transition.  
  
This struct is not related to [AnimatorTransition](Animations.AnimatorTransition.md) which is only available in the Editor and is used to build state machine transitions from code.  
  
Additional resources: [AnimatorStateInfo](AnimatorStateInfo.md) [Animator.GetAnimatorTransitionInfo](Animator.GetAnimatorTransitionInfo.md) [AnimatorControllerPlayable.GetAnimatorTransitionInfo](Animations.AnimatorControllerPlayable.GetAnimatorTransitionInfo.md).

```csharp
using UnityEngine;

// MonoBehaviour that sets the IK position and weight of the right hand when the character transitions to a "Grab" animation
// state.
[RequireComponent(typeof(Animator))]
public class GrabBehaviour : MonoBehaviour
{
    private Animator m_Animator;

    public Transform grabTarget;

    void Start()
    {
        m_Animator = GetComponent<Animator>();
    }

    void OnAnimatorIK(int layerIndex)
    {
        float ikWeight;

        var transitionInfo = m_Animator.GetAnimatorTransitionInfo(0);
        if (transitionInfo.IsName("Locomotion -> Grab"))
        {
            // When the character transitions from "Locomotion" to "Grab" state, do not immediately 
            // set the IK weight from 0 to 1 to avoid the hand instantly snapping to the target.
            // The IK weight changes at the same rate as the animation state. For example, when the
            // transition is halfway through, the IK weight is 0.5.
            ikWeight = transitionInfo.normalizedTime;
        }
        else
        {
            // The IK weight is 0 when the "Locomotion" state is active and 1 when the "Graph" state is active.
            ikWeight = m_Animator.GetCurrentAnimatorStateInfo(0).IsName("Grab") ? 1f : 0f;
        }

        m_Animator.SetIKPositionWeight(AvatarIKGoal.RightHand, ikWeight);
        if (ikWeight > 0f)
        {
            m_Animator.SetIKPosition(AvatarIKGoal.RightHand, grabTarget.position);
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [anyState](AnimatorTransitionInfo-anyState.md) | Returns true if the transition is from an AnyState node, or from Animator.CrossFade. |
| [duration](AnimatorTransitionInfo-duration.md) | Duration of the transition. |
| [durationUnit](AnimatorTransitionInfo-durationUnit.md) | The unit of the transition duration. |
| [fullPathHash](AnimatorTransitionInfo-fullPathHash.md) | The hash name of the Transition. |
| [nameHash](AnimatorTransitionInfo-nameHash.md) | The simplified name of the Transition. |
| [normalizedTime](AnimatorTransitionInfo-normalizedTime.md) | Normalized time of the Transition. |
| [userNameHash](AnimatorTransitionInfo-userNameHash.md) | The user-specified name of the Transition. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsName](AnimatorTransitionInfo.IsName.md) | Does name match the name of the active Transition. |
| [IsUserName](AnimatorTransitionInfo.IsUserName.md) | Does userName match the name of the active Transition. |
