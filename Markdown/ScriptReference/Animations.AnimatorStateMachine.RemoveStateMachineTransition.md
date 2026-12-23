---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.RemoveStateMachineTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.RemoveStateMachineTransition.html"
source_sha256: 85141c42572be5c61002f30687247b87053ea0fb6493e46adbc24efd5c3e7216
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).RemoveStateMachineTransition

## Declaration

```csharp
public bool RemoveStateMachineTransition(Animations.AnimatorStateMachine sourceStateMachine,
Animations.AnimatorTransition transition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transition | The transition to remove. |
| sourceStateMachine | The source state machine. |

### Description

Utility function to remove an outgoing transition from source state machine.

If the transition is a sub asset of the state machine, it will be deleted.
This function pushes an Undo operation.
