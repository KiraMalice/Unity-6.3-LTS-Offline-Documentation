---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateUpdate.html"
source_sha256: 82257cee967a8a9a4cf0bf4c92942a300920d23d4d2b6ef4e7e4beb0d255c19f
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateUpdate(Animator animator, AnimatorStateInfo animatorStateInfo, int layerIndex)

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

Invoked on each update frame except for the first and last frame. Implement this message to execute custom logic on a state by state basis.

OnStateUpdate is invoked every frame for the currently evaluated state, as well the next state and the interrupted state if applicable.  
**Note**: OnStateUpdate may be invoked multiple times on the same state if that state is synchronized on multiple layers.
