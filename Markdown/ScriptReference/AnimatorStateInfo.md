---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorStateInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorStateInfo.html"
source_sha256: daa2baa9390a5957299c86cf418ada17e5ca69b208389f7286e99dd48db6e3fe
---

# AnimatorStateInfo

struct in
UnityEngine

/

Implemented in:[UnityEngine.AnimationModule](UnityEngine.AnimationModule.md)

## Declaration

```csharp

```

### Description

Runtime information on the current or next animation state, managed by an Animator.

Use this struct to obtain information on the current animation state and its transitions. This information includes the name, duration, speed, and the looping status.  
  
You can also use `AnimatorStateInfo` to control animation timing and to handle blending, state changes, and event timing.  
  
Additional resources: [Animator](Animator.md), [AnimatorController](Animations.AnimatorController.md), [Animator.StringToHash](Animator.StringToHash.md).  
  
The following example demonstrates how to use `AnimatorStateInfo` to manage transitions and adjust playback in real-time.

```csharp
// This script demonstrate using AnimatorStateInfo to modify a parameter during animation.
// Ensure Animator has a "Run" state in Base Layer and a "SpeedMultiplier" parameter.

using UnityEngine;

[RequireComponent(typeof(Animator))]
public class AnimatorStateInfoExample : MonoBehaviour
{
    private Animator m_Animator;
    private readonly int m_RunStateHash = Animator.StringToHash("Base Layer.Run");

    void Start()
    {
        m_Animator = GetComponent<Animator>();
    }

    void Update()
    {
        // Retrieve the current animation state information
        AnimatorStateInfo stateInfo = m_Animator.GetCurrentAnimatorStateInfo(0);

        // Use the hashed name for comparison with the current state's full path hash
        if (stateInfo.fullPathHash == m_RunStateHash)
        {
            Debug.Log("Running state active. Normalized time: " + stateInfo.normalizedTime);

            // Perform actions based on the animation's progress
            if (stateInfo.normalizedTime > 0.5f && stateInfo.normalizedTime < 0.75f)
            {
                Debug.Log("Halfway through the Run animation.");
                m_Animator.SetFloat("SpeedMultiplier", 1.5f); // Adjust the playback speed
            }
        }
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [fullPathHash](AnimatorStateInfo-fullPathHash.md) | The full path hash for this state. |
| [length](AnimatorStateInfo-length.md) | Current duration of the state. |
| [loop](AnimatorStateInfo-loop.md) | Is the state looping. |
| [normalizedTime](AnimatorStateInfo-normalizedTime.md) | Normalized time of the State. |
| [shortNameHash](AnimatorStateInfo-shortNameHash.md) | The hash is generated using Animator.StringToHash. The hash does not include the name of the parent layer. |
| [speed](AnimatorStateInfo-speed.md) | The playback speed of the animation. 1 is the normal playback speed. |
| [speedMultiplier](AnimatorStateInfo-speedMultiplier.md) | The speed multiplier for this state. |
| [tagHash](AnimatorStateInfo-tagHash.md) | The Tag of the State. |

### Public Methods

| Method | Description |
| --- | --- |
| [IsName](AnimatorStateInfo.IsName.md) | Checks if name matches the name of the active state in the state machine. |
| [IsTag](AnimatorStateInfo.IsTag.md) | Checks whether the animation state has the specified tag. |
