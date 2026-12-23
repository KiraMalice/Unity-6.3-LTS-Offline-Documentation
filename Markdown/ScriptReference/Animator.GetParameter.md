---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.GetParameter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.GetParameter.html"
source_sha256: a98d3ee32af03ff8dd0aa1a19c44e2402f01306843f4a965ddb2bc55b9e1a736
---

# [Animator](Animator.md).GetParameter

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

## Declaration

```csharp
public AnimatorControllerParameter GetParameter(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index of the parameter to obtain. |

### Returns

**AnimatorControllerParameter**
The parameter at the given index.

### Description

Obtains a reference to the AnimatorControllerParameter at the given index.

Throws an `IndexOutOfRangeException` when the index is not in the range from greater than or equal to 0 to less than [Animator.parameterCount](Animator-parameterCount.md).

```csharp
using UnityEngine;

// This example demonstrates how to use the Animator.GetParameter method to get information about the parameters of an Animator controller.
[RequireComponent(typeof(Animator))]
public class GetParameterExample : MonoBehaviour
{
    Animator m_Animator;

    void Start()
    {
        m_Animator = GetComponent<Animator>();

        for (var i = 0; i < m_Animator.parameterCount; i++)
        {
            var parameter = m_Animator.GetParameter(i);
            Debug.Log($"Parameter {i}: {parameter.name} ({parameter.type})");
        }
    }
}
```

Additional resources: [AnimationParameters](../Manual/AnimationParameters.md) manual. [AnimatorController.parameters](Animations.AnimatorController-parameters.md) for accessing the list of parameters.
