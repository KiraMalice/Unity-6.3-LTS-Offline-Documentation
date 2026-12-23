---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddStateMachine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddStateMachine.html"
source_sha256: 6657d16cd32d3bc1bc476b4b0366ef9325841ad960f12f76bdb0fa4ba47f7fea
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddStateMachine

## Declaration

```csharp
public Animations.AnimatorStateMachine AddStateMachine(string name);
```

## Declaration

```csharp
public Animations.AnimatorStateMachine AddStateMachine(string name,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the new state machine. |
| position | The position of the state machine node. |

### Returns

**AnimatorStateMachine**
The newly created [AnimatorStateMachine](Animations.AnimatorStateMachine.md) state machine.

### Description

Utility function to add a state machine to the state machine.

The state machine asset that is created is added as a sub asset of the state machine.  
An example showing usage of this API can be found at the [AnimatorController](Animations.AnimatorController.md) page.

---

## Declaration

```csharp
public void AddStateMachine(Animations.AnimatorStateMachine stateMachine,
Vector3 position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateMachine | The state machine to add. |
| position | The position of the state machine node. |

### Description

Utility function to add a state machine to the state machine.

This function pushes an Undo operation.
