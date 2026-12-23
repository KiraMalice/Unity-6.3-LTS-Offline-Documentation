---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddEntryTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddEntryTransition.html"
source_sha256: d770aa9e4276f7ce6d5bdd677cb52c5feb7755c78bd1174dd0d560e5dcfb5be9
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddEntryTransition

## Declaration

```csharp
public Animations.AnimatorTransition AddEntryTransition(Animations.AnimatorState destinationState);
```

## Declaration

```csharp
public Animations.AnimatorTransition AddEntryTransition(Animations.AnimatorStateMachine destinationStateMachine);
```

### Parameters

| Parameter | Description |
| --- | --- |
| destinationState | The destination [AnimatorState](Animations.AnimatorState.md) state. |
| destinationStateMachine | The destination [AnimatorStateMachine](Animations.AnimatorStateMachine.md) state machine. |

### Description

Utility function to add an incoming transition to the exit of it's parent state machine.

The transition asset that is created is added as a sub asset of the state.  
An example showing usage of this API can be found at the [AnimatorController](Animations.AnimatorController.md) page.
