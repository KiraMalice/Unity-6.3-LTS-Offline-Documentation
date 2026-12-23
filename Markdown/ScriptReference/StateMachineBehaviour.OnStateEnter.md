---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateEnter.html"
source_sha256: b8a61a3d389bbee6689f4e438907e4847f6c3190fd4b4f94ce70afd40ef5aa67
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateEnter(Animator animator, AnimatorStateInfo animatorStateInfo, int layerIndex)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The Animator evaluating this state machine. |
| animatorStateInfo | Information about the entered state. |
| layerIndex | The current layer being evaluated. |

### Description

Invoked on the first update frame when a state machine evaluates this state. Implement this message to react to a new state starting.

OnStateEnter is invoked when a transition to a state is initiated. It will be invoked after [OnStateUpdate](StateMachineBehaviour.OnStateUpdate.md) of the current state.
  
**Note**: OnStateEnter may be invoked multiple times on the same state if that state is synchronized on multiple layers.
