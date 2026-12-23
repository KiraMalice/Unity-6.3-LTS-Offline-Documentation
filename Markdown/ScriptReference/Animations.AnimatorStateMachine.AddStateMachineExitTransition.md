---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddStateMachineExitTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddStateMachineExitTransition.html"
source_sha256: 2920b88ab977156d7026acec1b3de1006c9183a5b4dff1909d34eae3e6e2bb8e
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddStateMachineExitTransition

## Declaration

```csharp
public Animations.AnimatorTransition AddStateMachineExitTransition(Animations.AnimatorStateMachine sourceStateMachine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceStateMachine | The source state machine. |

### Description

Utility function to add an outgoing transition from the source state machine to the exit of it's parent state machine.

The transition asset that is created is added as a sub asset of the state.
This function pushes an Undo operation.
