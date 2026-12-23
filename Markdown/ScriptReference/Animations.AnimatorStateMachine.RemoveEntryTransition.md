---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.RemoveEntryTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.RemoveEntryTransition.html"
source_sha256: a560a276d9ae624a8c82ae918b5a911420850292f0267ab11e9e4ec15f4fc8be
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).RemoveEntryTransition

## Declaration

```csharp
public bool RemoveEntryTransition(Animations.AnimatorTransition transition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transition | The transition to remove. |

### Description

Utility function to remove an entry transition from the state machine.

If the transition is a sub asset of the state machine, it will be deleted.
This function pushes an Undo operation.
