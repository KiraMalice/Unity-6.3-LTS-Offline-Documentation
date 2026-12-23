---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.RemoveStateMachine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.RemoveStateMachine.html"
source_sha256: b1167c61a764c69f524dae7b3569b5eb0173edacbe7950119661c5d955773caf
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).RemoveStateMachine

## Declaration

```csharp
public void RemoveStateMachine(Animations.AnimatorStateMachine stateMachine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateMachine | The state machine to remove. |

### Description

Utility function to remove a state machine from its parent state machine.

If the state machine is a sub asset of the parent state machine, it will be deleted.
This function pushes an Undo operation.
