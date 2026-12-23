---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState.AddTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState.AddTransition.html"
source_sha256: 76e4cc7e24a4b8e0ff566c7a35aa25de91bf53a15bcac845d2e475c03264ab14
---

# [AnimatorState](Animations.AnimatorState.md).AddTransition

## Declaration

```csharp
public Animations.AnimatorStateTransition AddTransition(Animations.AnimatorState destinationState);
```

## Declaration

```csharp
public Animations.AnimatorStateTransition AddTransition(Animations.AnimatorState destinationState,
bool defaultExitTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultExitTime | If true, the exit time will be the equivalent of 0.25 second. |
| destinationState | The destination state. |

### Description

Utility function to add an outgoing transition to the destination state.

The transition asset that is created is added as a sub asset of the state.
This function pushes an Undo operation.

---

## Declaration

```csharp
public Animations.AnimatorStateTransition AddTransition(Animations.AnimatorStateMachine destinationStateMachine);
```

## Declaration

```csharp
public Animations.AnimatorStateTransition AddTransition(Animations.AnimatorStateMachine destinationStateMachine,
bool defaultExitTime);
```

### Parameters

| Parameter | Description |
| --- | --- |
| defaultExitTime | If true, the exit time will be the equivalent of 0.25 second. |
| destinationStateMachine | The destination state machine. |

### Description

Utility function to add an outgoing transition to the destination state machine.

The transition asset that is created is added as a sub asset of the state.
This function pushes an Undo operation.

---

## Declaration

```csharp
public void AddTransition(Animations.AnimatorStateTransition transition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transition | The transition to add. |

### Description

Utility function to add an outgoing transition.

This function pushes an Undo operation.
