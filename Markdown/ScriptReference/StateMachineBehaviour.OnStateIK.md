---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateIK.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateIK.html"
source_sha256: 809de48199b3c8ad1d28434f66c66191c30c3e33108733c68de47ebd9b4886e5
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateIK(Animator animator, AnimatorStateInfo animatorStateInfo, int layerIndex)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The Animator evaluating this state machine. |
| animatorStateInfo | Information about the state being evaluated. |
| layerIndex | The current layer being evaluated. |

### Description

Invoked during the Animator IK pass. Implement this message to modify the result of the animation after the evaluation of the state machine on a state by state basis.

OnStateIK is invoked every frame for the currently evaluated state, as well the next state and the interrupted state if applicable.
It will be invoked after [MonoBehaviour.OnAnimatorIK](MonoBehaviour.OnAnimatorIK.md).
  
**Note**: OnStateIK may be invoked multiple times on the same state if that state is synchronized on multiple layers.
