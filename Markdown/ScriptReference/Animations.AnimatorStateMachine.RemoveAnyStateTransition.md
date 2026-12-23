---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.RemoveAnyStateTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.RemoveAnyStateTransition.html"
source_sha256: 9f0adc5ada810ad4f993e7b60943705dd4a949946b9501429823a0648116703b
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).RemoveAnyStateTransition

## Declaration

```csharp
public bool RemoveAnyStateTransition(Animations.AnimatorStateTransition transition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transition | The AnyStat transition to remove. |

### Description

Utility function to remove an AnyState transition from the state machine.

If the transition is a sub asset of the state machine, it will be deleted.
This function pushes an Undo operation.
