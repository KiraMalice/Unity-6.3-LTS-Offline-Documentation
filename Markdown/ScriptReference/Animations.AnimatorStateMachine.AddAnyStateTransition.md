---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddAnyStateTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddAnyStateTransition.html"
source_sha256: d41f5f5be3b0313be69762430a67c831d01c32c16448dcddc804a5cc360290cb
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddAnyStateTransition

## Declaration

```csharp
public Animations.AnimatorStateTransition AddAnyStateTransition(Animations.AnimatorState destinationState);
```

## Declaration

```csharp
public Animations.AnimatorStateTransition AddAnyStateTransition(Animations.AnimatorStateMachine destinationStateMachine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| destinationState | The destination state. |
| destinationStateMachine | The destination statemachine. |

### Description

Utility function to add an AnyState transition to the specified state or statemachine.

The transition asset that is created is added as a sub asset of the state machine.
Its important that AnyStateTransitions are added to the root state machine. AnyStateTranistions added to a sub state machine will be discarded at runtime.
This function pushes an Undo operation.
