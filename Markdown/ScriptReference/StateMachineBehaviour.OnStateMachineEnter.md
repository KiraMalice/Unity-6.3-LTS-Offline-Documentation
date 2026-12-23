---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StateMachineBehaviour.OnStateMachineEnter.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StateMachineBehaviour.OnStateMachineEnter.html"
source_sha256: 6e4a2268ae5d911969e4f4f56d504aadbe501991501ea6ded52ce07cbc7dc5bd
---

# [StateMachineBehaviour](StateMachineBehaviour.md).OnStateMachineEnter

## Declaration

```csharp
public void OnStateMachineEnter(Animator animator,
int stateMachinePathHash);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The Animator evaluating the state machine. |
| stateMachinePathHash | The hash of the full path to the state machine. |

### Description

Invoked on the first update frame when taking a transition into a state machine. Implement this message to influence the entry transition into the sub-state machine.

**Notes**:  
- This message will only be invoked when a State Machine entry transition is taken. It will not be invoked if a direct transition to a state machine sub-state is taken.  
- Since this message is invoked during the evaluation of the state machine and can influence the transitions taken, implementing this message in your state machine prevents multithreaded state machine evaluation and may be a performance concern.
