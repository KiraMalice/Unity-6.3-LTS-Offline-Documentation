---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddState.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddState.html"
source_sha256: 36d6f251adad943bb89d8b94214b08847a425cfc3582396b20aeaad99b8654cc
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddState

## Declaration

```csharp
public Animations.AnimatorState AddState(string name);
```

## Declaration

```csharp
public Animations.AnimatorState AddState(string name,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the new state. |
| position | The position of the state node. |

### Returns

**AnimatorState**
The AnimatorState that was created for this state.

### Description

Utility function to add a state to the state machine.

The state asset that is created is added as a sub asset of the state machine. The API returns an [AnimatorState](Animations.AnimatorState.md) which you can use to add transitions.  
An example showing usage of this API can be found at the [AnimatorController](Animations.AnimatorController.md) page.

---

## Declaration

```csharp
public void AddState(Animations.AnimatorState state,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The state to add. |
| position | The position of the state node. |

### Description

Utility function to add a state to the state machine.

This function pushes an Undo operation.
