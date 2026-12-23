---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorState.RemoveTransition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorState.RemoveTransition.html"
source_sha256: a9f6642c3b2f185155d936afec669e7f064e630e6d676b49dc5a7eefe5faac40
---

# [AnimatorState](Animations.AnimatorState.md).RemoveTransition

## Declaration

```csharp
public void RemoveTransition(Animations.AnimatorStateTransition transition);
```

### Parameters

| Parameter | Description |
| --- | --- |
| transition | Transition to remove. |

### Description

Utility function to remove a transition from the state.

If the transition is a sub asset of the state, it will be deleted.
This function pushes an Undo operation.
