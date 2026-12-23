---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorStateMachine.AddStateMachineBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorStateMachine.AddStateMachineBehaviour.html"
source_sha256: 9f7a75d7f6fa9f2da62748b9c064e8b0cf117eed9e0f6a9329c8fa11f03635d1
---

# [AnimatorStateMachine](Animations.AnimatorStateMachine.md).AddStateMachineBehaviour

## Declaration

```csharp
public T AddStateMachineBehaviour();
```

### Description

Adds a state machine behaviour class of type T to the AnimatorStateMachine.
Note that there is no corresponding "Remove" method. To remove a state machine behaviour, use [Object.Destroy](Object.Destroy.md).

---

## Declaration

```csharp
public StateMachineBehaviour AddStateMachineBehaviour(Type stateMachineBehaviourType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stateMachineBehaviourType | The type of state machine behaviour class to add. |

### Description

A non-generic version of this method.
