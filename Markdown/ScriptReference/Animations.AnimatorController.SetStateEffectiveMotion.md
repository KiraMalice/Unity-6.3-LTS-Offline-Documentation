---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorController.SetStateEffectiveMotion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorController.SetStateEffectiveMotion.html"
source_sha256: fb351229c14afacc8ac8c870a7bcd6b8a168221c2228ceaec9e789f9297bc046
---

# [AnimatorController](Animations.AnimatorController.md).SetStateEffectiveMotion

## Declaration

```csharp
public void SetStateEffectiveMotion(Animations.AnimatorState state,
Motion motion);
```

## Declaration

```csharp
public void SetStateEffectiveMotion(Animations.AnimatorState state,
Motion motion,
int layerIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| state | The AnimatorState which we want to set the Motion. |
| motion | The Motion that will be set. |
| layerIndex | The layer to set the Motion. |

### Description

Sets the effective Motion for the AnimatorState. The Motion is either stored in the AnimatorStateMachine or in the AnimatorLayer's ovverrides. Use this function to set the Motion that is effectively used.
