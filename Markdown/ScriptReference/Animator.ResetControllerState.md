---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animator.ResetControllerState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animator.ResetControllerState.html"
source_sha256: 020622b85f507eabb50ad8bd5ac22faad64055a413b3f29347bd5aeb3b6b67a6
---

# 

[Switch to Manual](../Manual/class-Animator.md "Go to Animator Component in the Manual")

### Parameters

| Parameter | Description |
| --- | --- |
| resetParameters | Set to true to also reset the controller parameters to their default values. When set to false, only the controller state is reset. |

### Description

Resets the AnimatorController to its default state.

Use this method to reset the layers in the [AnimatorController](Animations.AnimatorController.md) to their default state.

```csharp
using UnityEngine;

// Press the Spacebar in Play Mode to reset the animator to the default state

[RequireComponent(typeof(Animator))]
public class AnimatorResetExample : MonoBehaviour
{
    // The Animator component on the GameObject this script is attached to.
    Animator m_Animator;

    void Start()
    {
        m_Animator = GetComponent<Animator>();
    }

    void Update()
    {
        if (Input.GetKeyDown(KeyCode.Space))
        {
            //This will reset the animator to the default state.
            m_Animator.ResetControllerState();
        }
    }
}
```
