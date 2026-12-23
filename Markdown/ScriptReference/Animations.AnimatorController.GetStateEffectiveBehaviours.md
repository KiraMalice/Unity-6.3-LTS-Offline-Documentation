---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.GetStateEffectiveBehaviours.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.GetStateEffectiveBehaviours.html"
source_sha256: 4c87cba4aeb663ec101b316885aaff927da8a06f282316b4e72b13ab50f4ee19
---

# [AnimatorController](Animations.AnimatorController.md).GetStateEffectiveBehaviours

## Declaration

```csharp
public StateMachineBehaviour[] GetStateEffectiveBehaviours(Animations.AnimatorState state,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The AnimatorState which we want the Behaviour list. |
| layerIndex | The layer that is queried. |

### Description

Gets the effective state machine behaviour list for the AnimatorState. Behaviours are either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to get Behaviour list that is effectively used.
