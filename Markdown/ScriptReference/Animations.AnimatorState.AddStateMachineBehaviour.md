---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState.AddStateMachineBehaviour.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState.AddStateMachineBehaviour.html"
source_sha256: c20099a6ccfe5aaee0ec3eac2975f0b0bb7a4cfee84d51ed1273c30f79636c2e
---

# [AnimatorState](Animations.AnimatorState.md).AddStateMachineBehaviour

## Declaration

```csharp
public T AddStateMachineBehaviour();
```

### Returns

**T**
The type of state machine behaviour to add.

### Description

Adds a state machine behaviour class of type T to the AnimatorState.
Note that there is no corresponding "Remove" method. To remove a state machine behaviour, use [Object.Destroy](Object.Destroy.md).

---

## Declaration

```csharp
public StateMachineBehaviour AddStateMachineBehaviour(Type stateMachineBehaviourType);
```

### Description

Non-generic version of this method.
