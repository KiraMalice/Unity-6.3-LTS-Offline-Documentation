---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SharedBetweenAnimatorsAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SharedBetweenAnimatorsAttribute.html"
source_sha256: 526c6fdbfbe80f45909bc92067ee4389bc24cd84add06a52014a60a5b6263baa
---

# SharedBetweenAnimatorsAttribute

class in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

The SharedBetweenAnimatorsAttribute specifies that this StateMachineBehaviour is instantiated only once and shared by all Animator instances. This attribute reduces the memory footprint for each controller instance.

You choose which StateMachineBehaviour uses this attribute. If your StateMachineBehaviour changes a member variable, this affects all other Animator instances that use it.
Additional resources: [StateMachineBehaviour](StateMachineBehaviour.md) class.

```csharp
using UnityEngine;

[SharedBetweenAnimators]
public class AttackBehaviour : StateMachineBehaviour
{
    public override void OnStateEnter(Animator animator, AnimatorStateInfo stateInfo, int layerIndex)
    {
        Debug.Log("OnStateEnter");
    }
}
```
