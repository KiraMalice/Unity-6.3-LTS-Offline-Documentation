---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateMove.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateMove.html"
source_sha256: 419df0a2d01633d27dfe2e3c6755257a6303ac32707ab193acc445570e0cfbf8
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateMove(Animator animator, AnimatorStateInfo animatorStateInfo, int layerIndex)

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

Invoked during the Animator Root Motion pass. Implement this message to modify the result of the animation root motion on a state by state basis.

OnStateMove is invoked every frame for the currently evaluated state, as well the next state and the interrupted state if applicable.  
It will be invoked after [MonoBehaviour.OnAnimatorMove](MonoBehaviour.OnAnimatorMove.md).  
**Note**: OnAnimatorMove may be invoked multiple times on the same state if that state is synchronized on multiple layers.
