---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateMachineExit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateMachineExit.html"
source_sha256: 16f920d126a666c59456aaab88e7b32602c7e4314ffa3cf6e5812249d4efc86e
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateMachineExit

## Declaration

```csharp
public void OnStateMachineExit(Animator animator,
int stateMachinePathHash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The Animator evaluating the state machine. |
| stateMachinePathHash | The hash of the full path to the state machine. |

### Description

Invoked on the last update frame when taking a transition out of a StateMachine. Implement this message to influence the exit transition out of the sub-state machine

**Notes**:  
- This message will only be invoked when a State Machine exit transition is taken. It will not be invoked if a direct transition to a state machine sub-state is taken.  
- Since this message is invoked during the evaluation of the state machine and can influence the transitions taken, implementing this message in your state machine prevents multithreaded state machine evaluation and may be a performance concern.
