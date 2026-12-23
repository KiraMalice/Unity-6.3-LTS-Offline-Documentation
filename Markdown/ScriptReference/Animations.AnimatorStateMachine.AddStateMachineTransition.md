---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddStateMachineTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddStateMachineTransition.html"
source_sha256: 0969a3a6f31e61e5f979889aee111b6a20f2b5e6be2c9602827a523c96aaca8a
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddStateMachineTransition

## Declaration

```csharp
public Animations.AnimatorTransition AddStateMachineTransition(Animations.AnimatorStateMachine sourceStateMachine);
```

## Declaration

```csharp
public Animations.AnimatorTransition AddStateMachineTransition(Animations.AnimatorStateMachine sourceStateMachine,
Animations.AnimatorStateMachine destinationStateMachine);
```

## Declaration

```csharp
public Animations.AnimatorTransition AddStateMachineTransition(Animations.AnimatorStateMachine sourceStateMachine,
Animations.AnimatorState destinationState);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sourceStateMachine | The source state machine. |
| destinationStateMachine | The destination state machine. |
| destinationState | The destination state. |

### Returns

**AnimatorTransition**
The [AnimatorTransition](Animations.AnimatorTransition.md) transition that was created.

### Description

Utility function to add an outgoing transition from the source state machine to the destination.

The transition asset that is created is added as a sub asset of the state.  
An example showing usage of this API can be found at the [AnimatorController](Animations.AnimatorController.md) page.
