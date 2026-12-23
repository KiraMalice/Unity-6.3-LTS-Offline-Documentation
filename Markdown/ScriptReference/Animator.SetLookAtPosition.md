---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.SetLookAtPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.SetLookAtPosition.html"
source_sha256: f5f307b5ee0e773a4a0fc4b0c4215deb5de8b78500c13708a6e2f67b2fb12dd9
---

# [Animator](Animator.md).SetLookAtPosition

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public void SetLookAtPosition(Vector3 lookAtPosition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lookAtPosition | The position in the world space to look at. |

### Description

Sets the look at position for a character during animations.

Use this method in conjunction with [Animator.SetLookAtWeight](Animator.SetLookAtWeight.md) to determine how strongly the character should look toward the specified position.  
  
You can only call [Animator.SetLookAtPosition](Animator.SetLookAtPosition.md) from the [MonoBehaviour.OnAnimatorIK](MonoBehaviour.OnAnimatorIK.md) or [StateMachineBehaviour.OnStateIK](StateMachineBehaviour.OnStateIK.md) callback. If called from a different context, this method has no effect and issues a warning.  
  
Additional resources: [Animator.SetLookAtWeight](Animator.SetLookAtWeight.md), [MonoBehaviour.OnAnimatorIK](MonoBehaviour.OnAnimatorIK.md), [StateMachineBehaviour.OnStateIK](StateMachineBehaviour.OnStateIK.md).

```csharp
using UnityEngine;

[RequireComponent(typeof(Animator))]
public class SetLookAtPositionExample : MonoBehaviour
{
    // The target to look at
    public Transform target;

    // The weight of the look at. This will determine how much the character will look at the target
    [Range(0, 1)]
    public float weight = 1f;

    Animator m_Animator;

    void Awake()
    {
        m_Animator = GetComponent<Animator>();

        if (target == null)
        {
            Debug.LogError("Target is not set. Please set the target to look at.");
        }
    }

    void OnAnimatorIK(int layerIndex)
    {
        if (m_Animator == null || target == null)
        {
            return;
        }

        // Set the look at weight
        m_Animator.SetLookAtWeight(weight);

        // Set the look at position to the target's position
        m_Animator.SetLookAtPosition(target.position);
    }
}
```
