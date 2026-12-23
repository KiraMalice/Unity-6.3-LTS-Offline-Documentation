---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetBehaviours.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetBehaviours.html"
source_sha256: 145c21f79c4a93b24520ae599e21124e6c17e7d384cbcce7c8aaafeee547b91e
---

# [Animator](Animator.md).GetBehaviours

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public T[] GetBehaviours();
```

### Description

Returns all [StateMachineBehaviour](StateMachineBehaviour.md) that match type `T` or are derived from `T`. Returns null if none are found.

```csharp
using UnityEngine;
using System.Collections;

// An example StateMachineBehaviour.
public class BreathBehaviour : StateMachineBehaviour
{
    public bool  fastBreath;

    // OnStateUpdate is called at each Update frame between OnStateEnter and OnStateExit callback
    override public void OnStateUpdate(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        animator.SetBool("FastBreath", fastBreath);
    }
}


public class RunBehaviour : StateMachineBehaviour
{
    // OnStateUpdate is called at each Update frame between OnStateEnter and OnStateExit callback
    override public void OnStateUpdate(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        BreathBehaviour[] breathBehaviours = animator.GetBehaviours<BreathBehaviour>();
        for (int i = 0; i < breathBehaviours.Length; i++)
            breathBehaviours[i].fastBreath = true;
    }
}
```
