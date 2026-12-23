---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorStateInfo.IsName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorStateInfo.IsName.html"
source_sha256: 83f657bc872cbfc41dba35384a6fb7cc4ba077b7b15e59223e6fb11c188505bd
---

# [AnimatorStateInfo](AnimatorStateInfo.md).IsName

## Declaration

```csharp
public bool IsName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name to check. |

### Returns

**bool**
True if the animation state has the given name, false otherwise.

### Description

Checks if `name` matches the name of the active state in the state machine.

The name should be in the form *Layer.Name* or *Layer.SubStateMachine.Name*. For example, `Base.Idle` or `Base.RunSM.JogForward`.  
  
This method calls [Animator.StringToHash](Animator.StringToHash.md) on the name parameter and compares it to [AnimatorStateInfo.shortNameHash](AnimatorStateInfo-shortNameHash.md) and [AnimatorStateInfo.fullPathHash](AnimatorStateInfo-fullPathHash.md) internally. If you call this method often, consider precomputing the hash of the name to improve performance.

```csharp
// This script demonstrates how to check if the current state of an Animator has a specific name.

using UnityEngine;

[RequireComponent(typeof(Animator))]
public class AnimatorStateInfoIsNameExample : MonoBehaviour
{
    // The Animator component on the GameObject this script is attached to.
    Animator m_Animator;

    void Start()
    {
        m_Animator = GetComponent<Animator>();
    }

    void Update()
    {
        // If the current state has the specified name, log a message.
        var stateInfo = m_Animator.GetCurrentAnimatorStateInfo(0);
        if (stateInfo.IsName("Base.Idle"))
        {
            Debug.Log($"Currently in state Base.Idle.");
        }
    }
}
```

Additional resources: [Animator.StringToHash](Animator.StringToHash.md) , [AnimatorStateInfo.IsTag](AnimatorStateInfo.IsTag.md).
