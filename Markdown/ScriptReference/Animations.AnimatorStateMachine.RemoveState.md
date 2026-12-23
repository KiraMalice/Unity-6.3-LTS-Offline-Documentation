---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.RemoveState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.RemoveState.html"
source_sha256: d12082c972007475c88a30cd274bc05f3f2e7fdc7849435467a52aee5675bf94
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).RemoveState

## Declaration

```csharp
public void RemoveState(Animations.AnimatorState state);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The state to remove. |

### Description

Utility function to remove a state from the state machine.

If the state is a sub asset of the state machine, it will be deleted.
This function pushes an Undo operation.
