---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.AddEffectiveStateMachineBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.AddEffectiveStateMachineBehaviour.html"
source_sha256: 9d8b0460d27a90e0e221b4394ef21ce48eb6c6ac1721884920c5608826609f50
---

# [AnimatorController](Animations.AnimatorController.md).AddEffectiveStateMachineBehaviour

## Declaration

```csharp
public T AddEffectiveStateMachineBehaviour(Animations.AnimatorState state,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The AnimatorState to add the Behaviour to. |
| layerIndex | The layer index. |

### Description

Adds a state machine behaviour class of a specific type to the AnimatorState for layer layerIndex.
This method should be used when you are dealing with synchronized layer and would like to add a state machine behaviour on a synchronized layer.
Note that there is no corresponding "Remove" method. To remove a state machine behaviour, use [Object.Destroy](Object.Destroy.md).

---

## Declaration

```csharp
public StateMachineBehaviour AddEffectiveStateMachineBehaviour(Type stateMachineBehaviourType,
Animations.AnimatorState state,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateMachineBehaviourType | The type of state machine behaviour to add. |
| state | The AnimatorState to add the Behaviour to. |
| layerIndex | The layer index. |

### Description

The non-generic version of this method.
