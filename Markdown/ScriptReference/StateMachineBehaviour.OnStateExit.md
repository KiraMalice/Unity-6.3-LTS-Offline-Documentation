---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateExit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateExit.html"
source_sha256: 471a20ac9bfb69be71febb6f314737808cf9a45d7fb840ab2fd4d5f19e71c0d5
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateExit(Animator animator, AnimatorStateInfo animatorStateInfo, int layerIndex)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The Animator evaluating this state machine. |
| animatorStateInfo | Information about the exited state. |
| layerIndex | The current layer being evaluated. |

### Description

Invoked on the last update frame when a state machine evaluates this state. Implement this message to react to a state ending.

OnStateExit is invoked when a transition to a state has completed or has been interrupted. It will be invoked before [OnStateUpdate](StateMachineBehaviour.OnStateUpdate.md) of the next state.
  
**Note**: OnStateExit may be invoked multiple times on the same state if that state is synchronized on multiple layers.
