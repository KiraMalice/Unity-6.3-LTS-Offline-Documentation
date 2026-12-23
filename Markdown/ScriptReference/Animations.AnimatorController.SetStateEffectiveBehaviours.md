---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.SetStateEffectiveBehaviours.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.SetStateEffectiveBehaviours.html"
source_sha256: 371598e55c7aaf93d285b76e1ff62c73f344ba2fd062534c5fedd3d7abed9651
---

# [AnimatorController](Animations.AnimatorController.md).SetStateEffectiveBehaviours(AnimatorState,int,StateMachineBehaviourInfo[])

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The AnimatorState which we want to set the Behaviour list. |
| layerIndex | The layer to set the Behaviour list. |
| behaviours | The Behaviour list that will be set. |

### Description

Sets the effective state machine Behaviour list for the AnimatorState. The Behaviour list is either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to set the Behaviour list that is effectively used.
